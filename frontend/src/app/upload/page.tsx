"use client";

import React, { useState } from 'react';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Layout from '@/components/layout/Layout';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { UploadCloud, CheckCircle, Loader2 } from 'lucide-react';

export default function UploadProposal() {
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState<'idle' | 'uploading' | 'processing' | 'completed'>('idle');
  const [progress, setProgress] = useState(0);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = () => {
    if (!file) return;
    setStatus('uploading');
    
    // Simulate upload progress
    let p = 0;
    const interval = setInterval(() => {
      p += 20;
      setProgress(p);
      if (p >= 100) {
        clearInterval(interval);
        setStatus('processing');
        // Simulate processing delay
        setTimeout(() => setStatus('completed'), 3000);
      }
    }, 500);
  };

  return (
    <ProtectedRoute allowedRoles={['researcher']}>
      <Layout>
        <div className="flex flex-col gap-6 w-full max-w-4xl mx-auto">
          <div>
            <h1 className="text-3xl font-bold tracking-tight">Submit Proposal</h1>
            <p className="text-muted-foreground">Upload your research proposal (PDF/DOCX) for AI evaluation.</p>
          </div>

          <Card>
            <CardHeader>
              <CardTitle>File Upload</CardTitle>
              <CardDescription>Drag and drop or click to select a file.</CardDescription>
            </CardHeader>
            <CardContent>
              {status === 'idle' && (
                <div className="border-2 border-dashed rounded-lg p-12 text-center hover:bg-muted/50 transition-colors">
                  <UploadCloud className="mx-auto h-12 w-12 text-muted-foreground mb-4" />
                  <div className="flex flex-col items-center gap-2">
                    <label className="cursor-pointer bg-primary text-primary-foreground px-4 py-2 rounded-md hover:bg-primary/90 transition-colors">
                      Select File
                      <input type="file" className="hidden" accept=".pdf,.doc,.docx" onChange={handleFileChange} />
                    </label>
                    {file && <p className="text-sm text-muted-foreground mt-2">Selected: {file.name}</p>}
                  </div>
                  {file && (
                    <button 
                      onClick={handleUpload}
                      className="mt-6 w-full bg-secondary text-secondary-foreground py-2 rounded-md hover:bg-secondary/80"
                    >
                      Start Upload & Processing
                    </button>
                  )}
                </div>
              )}

              {status === 'uploading' && (
                <div className="flex flex-col items-center justify-center p-12 gap-4">
                  <Loader2 className="h-8 w-8 animate-spin text-primary" />
                  <p>Uploading... {progress}%</p>
                  <div className="w-full bg-secondary h-2 rounded-full overflow-hidden">
                    <div className="bg-primary h-full transition-all duration-300" style={{ width: `${progress}%` }} />
                  </div>
                </div>
              )}

              {status === 'processing' && (
                <div className="flex flex-col items-center justify-center p-12 gap-4 text-center">
                  <Loader2 className="h-8 w-8 animate-spin text-orange-500" />
                  <h3 className="text-lg font-medium">Processing Document</h3>
                  <p className="text-sm text-muted-foreground">Running layout parsers, OCR, and AI models...</p>
                </div>
              )}

              {status === 'completed' && (
                <div className="flex flex-col items-center justify-center p-12 gap-4 text-center">
                  <CheckCircle className="h-16 w-16 text-green-500" />
                  <h3 className="text-2xl font-bold">Analysis Complete</h3>
                  <p className="text-muted-foreground">Your proposal has been successfully processed and evaluated.</p>
                  <button className="mt-4 px-6 py-2 bg-primary text-primary-foreground rounded-md hover:bg-primary/90">
                    View Evaluation Report
                  </button>
                </div>
              )}
            </CardContent>
          </Card>
        </div>
      </Layout>
    </ProtectedRoute>
  );
}
