export interface Job {
  job_id: number;
  job_title: string;
  employer_name: string;
  job_employment_type: string;
  job_publisher: string;
  job_apply_link: string;
  job_location: string;
}

export interface JobsResponse {
  user_id: number;
  resume_id: number;
  jobs: Job[];
  total_jobs: number;
  status: string;
}
