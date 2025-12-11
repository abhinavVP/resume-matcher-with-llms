"use client";

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';

interface ResumeData {
  [key: string]: string;
}

export default function MyResumePage() {
  const [resumeData, setResumeData] = useState<ResumeData | null>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    fetchResumeData();
  }, []);

  const fetchResumeData = async () => {
    try {
      const userId = localStorage.getItem('userId');
      const res = await fetch(`http://127.0.0.1:8000/resume/get/${userId}`);
      const data = await res.json();
      
      if (data.parsed_data) {
        setResumeData(data.parsed_data);
        console.log(resumeData);
      }
      setLoading(false);
    } catch (err) {
      console.error('Failed to fetch resume data:', err);
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <main className="p-8 max-w-3xl mx-auto">
        <h1 className="text-3xl font-bold mb-8 text-center">Loading...</h1>
      </main>
    );
  }

  if (!resumeData) {
    return (
      <main className="p-8 max-w-3xl mx-auto">
        <div className="text-center">
          <h1 className="text-3xl font-bold mb-8">My Resume</h1>
          <p className="text-lg text-gray-600 mb-6">Please upload your resume to see its contents here.</p>
          <button
            onClick={() => router.push('/upload')}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
          >
            Upload Resume
          </button>
        </div>
      </main>
    );
  }

  return (
    <main className="p-8 max-w-3xl mx-auto">
      <h1 className="text-3xl font-bold mb-8 text-center">My Resume</h1>
      
      <div className="space-y-8">
        {Object.entries(resumeData).map(([section, content]) => (
          section !== 'other' && (
            <div key={section} className="bg-white rounded-lg shadow p-6">
              <h2 className="text-xl font-semibold mb-4 text-gray-800 capitalize">
                {section.replace(/_/g, ' ')}
              </h2>
              <div className="text-gray-600 whitespace-pre-wrap">
                {content}
              </div>
            </div>
          )
        ))}
      </div>
    </main>
  );
}
