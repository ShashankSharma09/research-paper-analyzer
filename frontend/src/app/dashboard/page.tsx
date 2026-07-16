"use client";

import React, { useEffect, useState } from 'react';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Layout from '@/components/layout/Layout';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'; // Assumed shadcn component
import { FileText, AlertTriangle, TrendingUp } from 'lucide-react';

export default function Dashboard() {
  const [metrics, setMetrics] = useState({
    total: 0,
    anomalies: 0,
    avgScore: 0
  });

  // Mock fetching metrics on load
  useEffect(() => {
    // Ideally use RTK Query here
    setMetrics({
      total: 124,
      anomalies: 3,
      avgScore: 82.4
    });
  }, []);

  return (
    <ProtectedRoute allowedRoles={['reviewer']}>
      <Layout>
        <div className="flex flex-col gap-6 w-full">
          <div>
            <h1 className="text-3xl font-bold tracking-tight">Reviewer Dashboard</h1>
            <p className="text-muted-foreground">Overview of proposal evaluations and metrics.</p>
          </div>

          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            <Card>
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">Total Proposals</CardTitle>
                <FileText className="h-4 w-4 text-muted-foreground" />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{metrics.total}</div>
                <p className="text-xs text-muted-foreground">+20.1% from last month</p>
              </CardContent>
            </Card>
            <Card>
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">High Risk Anomalies</CardTitle>
                <AlertTriangle className="h-4 w-4 text-destructive" />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold text-destructive">{metrics.anomalies}</div>
                <p className="text-xs text-muted-foreground">Requires immediate attention</p>
              </CardContent>
            </Card>
            <Card>
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">Average Evaluation Score</CardTitle>
                <TrendingUp className="h-4 w-4 text-muted-foreground" />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{metrics.avgScore}</div>
                <p className="text-xs text-muted-foreground">+2.4 from last month</p>
              </CardContent>
            </Card>
          </div>

          <Card className="col-span-4">
            <CardHeader>
              <CardTitle>Recent Proposals</CardTitle>
            </CardHeader>
            <CardContent>
              {/* Mock Table */}
              <div className="rounded-md border">
                <table className="w-full text-sm text-left">
                  <thead className="text-xs text-muted-foreground uppercase bg-muted/50 border-b">
                    <tr>
                      <th className="px-6 py-3">Tracking ID</th>
                      <th className="px-6 py-3">Domain</th>
                      <th className="px-6 py-3">Score</th>
                      <th className="px-6 py-3">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr className="border-b">
                      <td className="px-6 py-4 font-medium">PROP-A1B2C3D4</td>
                      <td className="px-6 py-4">AI & Automation</td>
                      <td className="px-6 py-4">89.5</td>
                      <td className="px-6 py-4 text-green-600">Completed</td>
                    </tr>
                    <tr className="border-b">
                      <td className="px-6 py-4 font-medium">PROP-E5F6G7H8</td>
                      <td className="px-6 py-4">Environmental Research</td>
                      <td className="px-6 py-4">42.0</td>
                      <td className="px-6 py-4 text-destructive">Failed (Compliance)</td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </CardContent>
          </Card>
        </div>
      </Layout>
    </ProtectedRoute>
  );
}
