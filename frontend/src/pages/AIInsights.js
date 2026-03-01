import React, { useState } from 'react';
import api from '../api/client';
import { Sparkles, Loader2, AlertTriangle, Lightbulb } from 'lucide-react';

const AIInsights = () => {
  const [insights, setInsights] = useState(null);
  const [loading, setLoading] = useState(false);

  const generateInsights = async () => {
    setLoading(true);
    try {
      const res = await api.get('ai/insights/');
      setInsights(res.data);
    } catch (error) {
      console.error("AI Insight error", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="text-center mb-8">
        <h1 className="text-3xl font-extrabold text-gray-900 flex items-center justify-center">
          <Sparkles className="w-8 h-8 mr-2 text-indigo-600" /> AI Financial Advisor
        </h1>
        <p className="mt-2 text-gray-600">Get personalized insights and savings tips based on your spending habits.</p>
        {!insights && !loading && (
          <button
            onClick={generateInsights}
            className="mt-6 bg-indigo-600 text-white px-8 py-3 rounded-full font-semibold hover:bg-indigo-700 shadow-lg transform hover:scale-105 transition"
          >
            Generate AI Insights
          </button>
        )}
      </div>

      {loading && (
        <div className="flex flex-col items-center justify-center py-20">
          <Loader2 className="w-12 h-12 text-indigo-600 animate-spin mb-4" />
          <p className="text-gray-500 font-medium">Analyzing your data with GPT-3.5...</p>
        </div>
      )}

      {insights && (
        <div className="space-y-6">
          <div className="bg-white p-6 rounded-xl shadow-sm border border-indigo-100">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Financial Summary</h2>
            <p className="text-gray-700 leading-relaxed">{insights.summary}</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-red-50 p-6 rounded-xl border border-red-100">
              <h3 className="text-lg font-bold text-red-800 flex items-center mb-3">
                <AlertTriangle className="w-5 h-5 mr-2" /> Overspending Alerts
              </h3>
              <p className="text-red-700">{insights.overspending}</p>
            </div>

            <div className="bg-green-50 p-6 rounded-xl border border-green-100">
              <h3 className="text-lg font-bold text-green-800 flex items-center mb-3">
                <Lightbulb className="w-5 h-5 mr-2" /> Smart Savings Tips
              </h3>
              <ul className="list-disc list-inside text-green-700 space-y-2">
                {insights.recommendations?.map((rec, i) => (
                  <li key={i}>{rec}</li>
                ))}
              </ul>
            </div>
          </div>
          
          <button
            onClick={generateInsights}
            className="w-full text-indigo-600 font-medium hover:underline text-center mt-4"
          >
            Refresh Insights
          </button>
        </div>
      )}
    </div>
  );
};

export default AIInsights;
