'use client';

import Link from 'next/link';
import { useAuth } from '@/app/context/AuthContext';

const Navbar = () => {
  const { isAuthenticated, logout } = useAuth();

  return (
    <nav className="bg-gray-800 p-4">
      <div className="container mx-auto flex justify-between items-center">
        <Link href="/" className="text-white font-bold text-xl">
          Resume Matcher
        </Link>
        
        <div className="flex space-x-6">
          <Link href="/" className="text-white hover:text-gray-300">
            Home
          </Link>
          
          {isAuthenticated ? (
            <>
              <Link href="/upload" className="text-white hover:text-gray-300">
                Upload Resume
              </Link>
              <Link href="/my-resume" className="text-white hover:text-gray-300">
                My Resume
              </Link>
              <Link href="/jobs" className="text-white hover:text-gray-300">
                Jobs
              </Link>
              <button
                onClick={logout}
                className="text-white hover:text-gray-300"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link href="/login" className="text-white hover:text-gray-300">
                Login
              </Link>
              <Link href="/register" className="text-white hover:text-gray-300">
                Register
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}

export default Navbar