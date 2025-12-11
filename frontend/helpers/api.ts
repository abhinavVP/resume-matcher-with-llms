export async function callAPI(endpoint: string) {
  	const res = await fetch(`http://127.0.0.1:8000${endpoint}`);
  	if (!res.ok) throw new Error("API request failed");
  	return res.json();
}

export async function fetchUserJobs(userId: string) {
  	const res = await fetch(`http://127.0.0.1:8000/jobs/user/${userId}`);
  	if (!res.ok) throw new Error("Failed to fetch jobs");
  	return res.json();
}
