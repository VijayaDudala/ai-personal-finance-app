import json
from rest_framework import viewsets, permissions, status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Sum
from .models import Transaction
from .serializers import TransactionSerializer, UserSerializer
from .ai_service import generate_financial_insights

class RegisterView(generics.CreateAPIView):
    queryset = Transaction.objects.all() # Dummy requirement for generics
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserSerializer
    
    def post(self, request, *args, **kwargs):
        from django.contrib.auth.models import User
        data = request.data
        if User.objects.filter(username=data['username']).exists():
            return Response({"error": "User already exists"}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=data['username'], password=data['password'], email=data.get('email', ''))
        return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)

class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        transactions = Transaction.objects.filter(user=user)
        
        total_income = transactions.filter(transaction_type='INCOME').aggregate(Sum('amount'))['amount__sum'] or 0
        total_expense = transactions.filter(transaction_type='EXPENSE').aggregate(Sum('amount'))['amount__sum'] or 0
        
        balance = total_income - total_expense
        
        # Categorized Expenses for Chart
        category_data = transactions.filter(transaction_type='EXPENSE').values('category').annotate(value=Sum('amount'))
        
        # Recent trends (Mocked for dashboard example)
        # In a real app, you'd group by month/day
        
        return Response({
            "total_balance": balance,
            "total_income": total_income,
            "total_expense": total_expense,
            "category_data": category_data,
            "recent_transactions": TransactionSerializer(transactions[:5], many=True).data
        })

class AIInsightView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        # Get the last 30 transactions for context
        transactions = Transaction.objects.filter(user=user).order_by('-date')[:30]
        
        data_text = []
        for t in transactions:
            data_text.append(f"{t.date}: {t.transaction_type} - {t.amount} ({t.category} - {t.title})")
        
        insights = generate_financial_insights("\n".join(data_text))
        
        if isinstance(insights, str):
            insights = json.loads(insights)
            
        return Response(insights)
