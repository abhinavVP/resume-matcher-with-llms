"use client";

import { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { useRouter, usePathname } from 'next/navigation';

interface AuthContextType {
	isAuthenticated: boolean;
	userId: string | null;
	login: (userId: string) => void;
	logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
	const [isAuthenticated, setIsAuthenticated] = useState(false);
	const [userId, setUserId] = useState<string | null>(null);
	const router = useRouter();
	const pathname = usePathname();

	
	const protectedRoutes = ['/upload', '/my-resume', '/jobs'];

	useEffect(() => {
		const storedUserId = localStorage.getItem('userId');
		if (storedUserId) {
			setIsAuthenticated(true);
			setUserId(storedUserId);
		} else if (protectedRoutes.includes(pathname)) {
			router.push('/login');
		}
	}, [pathname, router]);

	const login = (newUserId: string) => {
		localStorage.setItem('userId', newUserId);
		setIsAuthenticated(true);
		setUserId(newUserId);
	};

	const logout = () => {
		localStorage.removeItem('userId');
		setIsAuthenticated(false);
		setUserId(null);
		router.push('/login');
	};

	return (
		<AuthContext.Provider value={{ isAuthenticated, userId, login, logout }}>
		{children}
		</AuthContext.Provider>
	);
}

export function useAuth() {
	const context = useContext(AuthContext);
	if (context === undefined) {
		throw new Error('useAuth must be used within an AuthProvider');
	}
	return context;
}