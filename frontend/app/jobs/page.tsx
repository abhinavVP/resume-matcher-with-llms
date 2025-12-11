"use client";

import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { fetchUserJobs } from '../../helpers/api';
import { JobsResponse, Job } from '../../types/job';

export default function JobsPage() {
  const { userId } = useAuth();
  const [jobs, setJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [totalJobs, setTotalJobs] = useState(0);

  useEffect(() => {
    if (userId) {
      loadJobs();
    }
  }, [userId]);

  const loadJobs = async () => {
    try {
      setLoading(true);
      setError(null);
      const response: JobsResponse = await fetchUserJobs(userId!);
      setJobs(response.jobs);
      setTotalJobs(response.total_jobs);
    } catch (err) {
      setError('Failed to load jobs. Please try again later.');
      console.error('Error loading jobs:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleApplyClick = (applyLink: string) => {
    window.open(applyLink, '_blank', 'noopener,noreferrer');
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading your matched jobs...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="text-red-500 text-6xl mb-4">⚠️</div>
          <h2 className="text-2xl font-bold text-gray-900 mb-2">Oops! Something went wrong</h2>
          <p className="text-gray-600 mb-4">{error}</p>
          <button
            onClick={loadJobs}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Your Matched Jobs</h1>
          <p className="text-gray-600">
            {totalJobs > 0 
              ? `Found ${totalJobs} jobs that match your resume`
              : 'No jobs found yet. Make sure you have uploaded your resume and the job search has completed.'
            }
          </p>
        </div>

        
        {totalJobs > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {jobs.map((job) => (
              <JobCard key={job.job_id} job={job} onApplyClick={handleApplyClick} />
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <div className="text-gray-400 text-6xl mb-4">💼</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">No Jobs Found</h3>
            <p className="text-gray-600 mb-6">
              It looks like no jobs have been matched to your resume yet. This could mean:
            </p>
            <ul className="text-left text-gray-600 max-w-md mx-auto space-y-2">
              <li>• Your resume hasn't been processed yet</li>
              <li>• The job search is still in progress</li>
              <li>• No matching jobs were found for your profile</li>
            </ul>
            <button
              onClick={loadJobs}
              className="mt-6 bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors"
            >
              Refresh Jobs
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

interface JobCardProps {
  job: Job;
  onApplyClick: (applyLink: string) => void;
}

function JobCard({ job, onApplyClick }: JobCardProps) {
  return (
    <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow duration-200 p-6 border border-gray-200">
      {/* Job Title and Employer - Larger text */}
      <div className="mb-4">
        <h3 className="text-xl font-bold text-gray-900 mb-1 line-clamp-2">
          {job.job_title}
        </h3>
        <p className="text-lg font-semibold text-blue-600">
          {job.employer_name}
        </p>
      </div>

      {/* Employment Type and Location */}
      <div className="mb-4">
        <div className="flex items-center text-sm text-gray-600 mb-1">
          <span className="font-medium">Type:</span>
          <span className="ml-2 px-2 py-1 bg-green-100 text-green-800 rounded-full text-xs font-medium">
            {job.job_employment_type}
          </span>
        </div>
        <div className="flex items-center text-sm text-gray-600">
          <span className="font-medium">Location:</span>
          <span className="ml-2">{job.job_location || 'Not specified'}</span>
        </div>
      </div>

      {/* Publisher and Apply Button */}
      <div className="flex items-center justify-between pt-4 border-t border-gray-100">
        <div className="text-sm text-gray-500">
          <span className="font-medium">Source:</span>
          <span className="ml-1">{job.job_publisher}</span>
        </div>
        <button
          onClick={() => onApplyClick(job.job_apply_link)}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
        >
          Apply Now
        </button>
      </div>
    </div>
  );
}
