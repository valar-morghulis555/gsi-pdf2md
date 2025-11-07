import React, { useRef, useState } from 'react';
import type { UploadedFile } from '../types';

interface FileUploadProps {
  onFilesSelected: (files: File[]) => void;
  uploading: boolean;
}

export const FileUpload: React.FC<FileUploadProps> = ({
  onFilesSelected,
  uploading,
}) => {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [isDragOver, setIsDragOver] = useState(false);

  const handleFileSelect = (event: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(event.target.files || []);
    if (files.length > 0) {
      onFilesSelected(files);
    }
    // 重置input以允许重新选择相同文件
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleDragOver = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragOver(true);
  };

  const handleDragLeave = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragOver(false);
  };

  const handleDrop = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragOver(false);

    const files = Array.from(event.dataTransfer.files).filter(
      (file) => file.type === 'application/pdf'
    );

    if (files.length > 0) {
      onFilesSelected(files);
    } else {
      alert('请上传PDF文件');
    }
  };

  const handleClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <div className="upload-section">
      <div
        className={`upload-zone ${isDragOver ? 'drag-over' : ''}`}
        onClick={handleClick}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <div className="upload-icon">📄</div>
        <h3>点击或拖拽上传PDF文件</h3>
        <p>支持单个或批量上传（最多10个文件，每个文件最大50MB）</p>
        {uploading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>上传中...</p>
          </div>
        )}
      </div>
      <input
        ref={fileInputRef}
        type="file"
        className="file-input"
        accept=".pdf"
        multiple
        onChange={handleFileSelect}
        disabled={uploading}
      />
    </div>
  );
};
