"use client";

import React from 'react';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Layout from '@/components/layout/Layout';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { CheckCircle, AlertTriangle, FileText, Brain, ShieldAlert } from 'lucide-react';

export default function ProposalEvaluation({ params }: { params: { id: string } }) {
  // In a real implementation, fetch data dynamically using params.id
  const { id } = params;

  return (
    <ProtectedRoute allowedRoles={['reviewer', 'researcher']}>
      <Layout>
        <div className="flex flex-col gap-6 w-full">
          {/* Header */}
          <div className="flex items-center justify-between border-b pb-4">
            <div>
              <div className="flex items-center gap-3 mb-2">
                <h1 className="text-3xl font-bold tracking-tight">AI Driven Sustainability in Mining</h1>
                <span className="px-3 py-1 bg-green-100 text-green-800 text-xs rounded-full font-medium">
                  Completed
                </span>
              </div>
              <p className="text-muted-foreground flex gap-2">
                <span>Tracking ID: {id}</span> • <span>Domain: AI & Automation</span>
              </p>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Left Column - Parsed text/Abstract */}
            <div className="lg:col-span-2 flex flex-col gap-6">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <FileText className="h-5 w-5" /> Executive Summary
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-sm leading-relaxed text-muted-foreground">
                    This proposal details a comprehensive approach to integrating artificial intelligence 
                    into traditional mining operations to enhance sustainability and safety. The methodology 
                    relies on deep learning for predictive maintenance and environmental impact modeling...
                  </p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Brain className="h-5 w-5" /> AI Recommendations
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <ul className="list-disc pl-5 space-y-2 text-sm text-muted-foreground">
                    <li>The methodology is structurally sound but lacks detailed technical specifications for the sensor arrays.</li>
                    <li>Budget allocation for travel appears abnormally high compared to similar proposals in this domain.</li>
                    <li>Suggested Reviewer: Dr. Sarah Jenkins (Expert in Mining AI).</li>
                  </ul>
                </CardContent>
              </Card>
            </div>

            {/* Right Column - Scores and Risks */}
            <div className="flex flex-col gap-6">
              <Card>
                <CardHeader className="bg-muted/30">
                  <CardTitle className="text-lg">Overall Evaluation</CardTitle>
                </CardHeader>
                <CardContent className="pt-6">
                  <div className="flex flex-col items-center justify-center">
                    <div className="text-6xl font-bold text-primary mb-2">85.0</div>
                    <span className="text-sm font-medium text-muted-foreground">Out of 100</span>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="pb-2">
                  <CardTitle className="text-lg flex items-center justify-between">
                    Novelty Score
                    <span className="text-green-600 font-bold">92%</span>
                  </CardTitle>
                  <CardDescription>Based on semantic similarity search against 12,000 past proposals.</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="flex items-center gap-2 text-sm text-green-700 bg-green-50 p-2 rounded-md mt-2">
                    <CheckCircle className="h-4 w-4" /> Low duplicate risk
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="pb-2">
                  <CardTitle className="text-lg flex items-center justify-between">
                    Financial Risk
                    <span className="text-orange-500 font-bold">Medium</span>
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="flex items-start gap-2 text-sm text-orange-800 bg-orange-50 p-3 rounded-md mt-2">
                    <ShieldAlert className="h-5 w-5 mt-0.5 shrink-0" />
                    <p>Travel costs exceed the 10% limit by 4.5% (Reduce by at least ₹2,00,000).</p>
                  </div>
                </CardContent>
              </Card>
            </div>
          </div>
        </div>
      </Layout>
    </ProtectedRoute>
  );
}
