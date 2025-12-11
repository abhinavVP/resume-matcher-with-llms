"use client";

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../context/AuthContext';
import Link from 'next/link';

interface LoginResponse {
	success?: string;
	user_id?: string;
	error?: {
		code: number;
		detail: string;
	};
}

export default function LoginPage() {
	const { login, isAuthenticated } = useAuth();
	const router = useRouter();

	useEffect(() => {
		if (isAuthenticated) {
		router.push('/my-resume');
		}
	}, [isAuthenticated, router]);

	const [formData, setFormData] = useState({
		username: '',
		password: '',
	});
	const [loading, setLoading] = useState(false);
	const [message, setMessage] = useState<{ text: string; isError: boolean } | null>(null);

	const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
		const { name, value } = e.target;
		setFormData(prev => ({
		...prev,
		[name]: value
		}));
	};

	const handleSubmit = async (e: React.FormEvent) => {
		e.preventDefault();
		setLoading(true);
		setMessage(null);

		console.log('Sending login data:', formData);

		try {
		const res = await fetch('http://127.0.0.1:8000/auth/login', {
			method: 'POST',
			headers: {
			'Content-Type': 'application/json',
			},
			body: JSON.stringify({
			username: String(formData.username).trim(),
			password: String(formData.password).trim()
			}),
		});

		const data: LoginResponse = await res.json();
		console.log('Server response:', data);

		if (res.ok && data.user_id) {
			setMessage({
			text: `Login successful!`,
			isError: false,
			});
			login(data.user_id);
			router.push('/');
		} else {
			if (res.status === 422) {
			setMessage({
				text: 'Invalid input: Please check your username and password format.',
				isError: true,
			});
			} else {
			setMessage({
				text: data.error?.detail || 'Login failed. Please try again.',
				isError: true,
			});
			}
			console.error('Login error:', {
			status: res.status,
			data: data
			});
		}
		} catch (err) {
		console.error('Login error:', err);
		setMessage({
			text: 'An error occurred. Please try again.',
			isError: true,
		});
		} finally {
		setLoading(false);
		}
	};

	return (
		<main className="min-h-screen flex items-center justify-center p-4">
		<div className="w-full max-w-md">
			<h1 className="text-3xl font-bold text-center mb-8">Login</h1>
			
			<form onSubmit={handleSubmit} className="space-y-6 bg-white p-8 rounded-lg shadow">
			<div>
				<label htmlFor="username" className="block text-sm font-medium text-gray-700 mb-2">
				Username
				</label>
				<input
				id="username"
				name="username"
				type="text"
				required
				value={formData.username}
				onChange={handleChange}
				className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
				placeholder="Enter your username"
				/>
			</div>

			<div>
				<label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-2">
				Password
				</label>
				<input
				id="password"
				name="password"
				type="password"
				required
				value={formData.password}
				onChange={handleChange}
				className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
				placeholder="Enter your password"
				/>
			</div>

			<button
				type="submit"
				disabled={loading}
				className={`
				w-full py-3 px-4 text-white rounded-md transition-colors duration-200
				${loading 
					? 'bg-gray-400 cursor-not-allowed' 
					: 'bg-blue-600 hover:bg-blue-700'}
				`}
			>
				{loading ? 'Logging in...' : 'Login'}
			</button>
			</form>

			<p className="mt-4 text-center text-sm text-gray-600">
			No account?{' '}
			<Link href="/register" className="text-blue-600 hover:text-blue-500 font-medium">
				Register here
			</Link>
			</p>

			{message && (
			<div className={`
				mt-4 p-4 rounded-md text-center
				${message.isError 
				? 'bg-red-50 text-red-700 border border-red-200' 
				: 'bg-green-50 text-green-700 border border-green-200'}
			`}>
				{message.text}
			</div>
			)}
		</div>
		</main>
	);
}