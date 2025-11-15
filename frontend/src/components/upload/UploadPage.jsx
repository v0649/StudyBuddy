// frontend/src/components/upload/UploadPage.jsx
import React, { useState } from 'react';
import { Upload, FileText, Image, CheckCircle } from 'lucide-react';
import { Navbar } from '../layout/Navbar';
import { HologramContainer } from '../common/HologramContainer';
import { NeonButton } from '../common/NeonButton';
import { LoadingSpinner } from '../common/LoadingSpinner';
import axios from 'axios';

export const UploadPage = () => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [extractedText, setExtractedText] = useState('');
  const [dragActive, setDragActive] = useState(false);
  
  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };
  
  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };
  
  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };
  
  const handleUpload = async () => {
    if (!file) return;
    
    setUploading(true);
    setSuccess(false);
    
    try {
      const token = localStorage.getItem('token');
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await axios.post(
        `${import.meta.env.VITE_API_URL}/upload/`,
        formData,
        {
          headers: {
            Authorization: `Bearer ${token}`,
            'Content-Type': 'multipart/form-data'
          }
        }
      );
      
      setExtractedText(response.data.extracted_text);
      setSuccess(true);
    } catch (error) {
      alert('Upload failed: ' + (error.response?.data?.detail || error.message));
    } finally {
      setUploading(false);
    }
  };
  
  return (
    <div className="min-h-screen cyber-bg">
      <Navbar />
      
      <div className="container mx-auto px-6 py-8">
        <HologramContainer title="Content Upload">
          
          {/* Drag & Drop Zone */}
          <div
            className={`
              border-4 border-dashed rounded-xl p-12 text-center transition-all
              ${dragActive ? 'border-neon-cyan bg-neon-cyan/10' : 'border-neon-purple/30'}
              ${file ? 'bg-neon-pink/5' : ''}
            `}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
          >
            {!file ? (
              <>
                <Upload className="mx-auto mb-4 text-neon-cyan" size={64} />
                <h3 className="text-xl font-orbitron text-neon-cyan mb-2">
                  Drop files here or click to browse
                </h3>
                <p className="text-gray-400 mb-4">
                  Supported: PDF, PNG, JPG, JPEG, TXT
                </p>
                <input
                  type="file"
                  id="file-upload"
                  className="hidden"
                  accept=".pdf,.png,.jpg,.jpeg,.txt"
                  onChange={handleChange}
                />
                <label htmlFor="file-upload">
                  <NeonButton as="span" variant="outline">
                    Browse Files
                  </NeonButton>
                </label>
              </>
            ) : (
              <>
                <CheckCircle className="mx-auto mb-4 text-green-500" size={64} />
                <h3 className="text-xl font-orbitron text-green-500 mb-2">
                  {file.name}
                </h3>
                <p className="text-gray-400 mb-4">
                  {(file.size / 1024 / 1024).toFixed(2)} MB
                </p>
                <div className="space-x-4">
                  <NeonButton onClick={handleUpload} variant="primary" disabled={uploading}>
                    {uploading ? 'Processing...' : 'Upload & Process'}
                  </NeonButton>
                  <NeonButton onClick={() => setFile(null)} variant="outline">
                    Remove
                  </NeonButton>
                </div>
              </>
            )}
          </div>
          
          {/* Loading */}
          {uploading && (
            <div className="mt-8">
              <LoadingSpinner text="Extracting and processing content..." />
            </div>
          )}
          
          {/* Success & Extracted Text */}
          {success && extractedText && (
            <div className="mt-8 hologram rounded-lg p-6">
              <h3 className="text-neon-cyan font-bold mb-4 flex items-center">
                <FileText className="mr-2" />
                Extracted Text Preview
              </h3>
              <div className="bg-cyber-darker rounded-lg p-4 max-h-96 overflow-y-auto terminal-text text-green-500">
                {extractedText.substring(0, 1000)}...
              </div>
              <div className="mt-4">
                <NeonButton onClick={() => window.location.href = '/content'} variant="primary">
                  Generate Content
                </NeonButton>
              </div>
            </div>
          )}
        </HologramContainer>
      </div>
    </div>
  );
};