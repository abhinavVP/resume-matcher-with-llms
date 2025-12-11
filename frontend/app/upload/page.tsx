"use client";

import { useState } from "react";
import Image from 'next/image';

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setMessage("Please select a file first.");
      return;
    }

    const userId = localStorage.getItem('userId');
    if (!userId) {
      setMessage("Please login first");
      return;
    }

    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);
    formData.append("user_id", userId);

    try {
      const res = await fetch("http://127.0.0.1:8000/resume/upload", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      setMessage(`Resume uploaded successfully!`);
      console.log(data.data['other']);
    } catch (err) {
      setMessage("Upload failed. Please try again.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="p-8 max-w-md mx-auto">
      <h1 className="text-3xl font-bold mb-8 text-center">Upload Your Resume</h1>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="flex flex-col items-center justify-center w-full p-6 border-2 rounded-lg border-gray-300 max-w-md mx-auto">
          <Image 
            src="/file.svg" 
            alt="upload" 
            width={40} 
            height={40} 
            className="mb-4"
          />
          
          <div className="flex flex-col items-center space-y-4">
            {file ? (
              <>
                <p className="text-lg font-medium text-black-700">{file.name}</p>
                <div className="relative">
                  <input
                    type="file"
                    accept=".pdf,.doc,.docx"
                    onChange={handleChange}
                    className="opacity-0 absolute inset-0 w-full h-full cursor-pointer"
                  />
                  <button
                    type="button"
                    className="px-4 py-2 rounded-full text-sm font-semibold bg-blue-50 text-blue-700 hover:bg-blue-100"
                    onClick={(e) => e.preventDefault()}
                  >
                    Choose Different File
                  </button>
                </div>
              </>
            ) : (
              <div className="relative">
                <input
                  type="file"
                  accept=".pdf,.doc,.docx"
                  onChange={handleChange}
                  className="opacity-0 absolute inset-0 w-full h-full cursor-pointer"
                />
                <button
                  type="button"
                  className="px-4 py-2 rounded-full text-sm font-semibold bg-blue-50 text-blue-700 hover:bg-blue-100"
                  onClick={(e) => e.preventDefault()}
                >
                  Choose File
                </button>
              </div>
            )}
            <p className="text-xs text-gray-500">
              Accepted format: PDF
            </p>
          </div>
        </div>

        <button
          type="submit"
          disabled={loading || !file}
          className={`
            max-w-md w-full px-4 py-3 text-white rounded-lg mx-auto block
            transition-colors duration-300
            ${loading 
              ? "bg-gray-400 cursor-not-allowed" 
              : "bg-blue-600 hover:bg-blue-700"}
          `}
        >
          {loading ? "Uploading..." : "Upload Resume"}
        </button>
      </form>

      {message && (
        <div className={`
          mt-6 p-4 rounded-lg text-center
          ${message.includes("failed") ? "bg-red-100 text-red-700" : "bg-green-100 text-green-700"}
        `}>
          {message}
        </div>
      )}
    </main>
  );
}
