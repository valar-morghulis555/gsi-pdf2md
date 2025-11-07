import React from 'react';
import { api } from '../api/client';
import type { UploadedFile, ConversionResult } from '../types';

interface ResultDisplayProps {
  files: UploadedFile[];
  results: Map<string, ConversionResult>;
  onRemoveFile: (fileId: string) => void;
}

export const ResultDisplay: React.FC<ResultDisplayProps> = ({
  files,
  results,
  onRemoveFile,
}) => {
  const formatFileSize = (bytes: number): string => {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(2) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(2) + ' MB';
  };

  const handleDownload = (fileId: string) => {
    const url = api.downloadMarkdown(fileId);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${fileId}.md`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const getStatusBadge = (result?: ConversionResult) => {
    if (!result) return null;

    const statusConfig = {
      completed: { className: 'completed', text: '转换成功' },
      failed: { className: 'failed', text: '转换失败' },
      processing: { className: 'processing', text: '转换中...' },
      pending: { className: 'processing', text: '等待中...' },
    };

    const config = statusConfig[result.status];
    return <span className={`file-status ${config.className}`}>{config.text}</span>;
  };

  if (files.length === 0) {
    return null;
  }

  return (
    <div className="files-section">
      <h3>文件列表 ({files.length})</h3>
      <ul className="file-list">
        {files.map((file) => {
          const result = results.get(file.file_id);
          return (
            <li key={file.file_id} className="file-item">
              <div className="file-info">
                <div className="file-name">{file.filename}</div>
                <div className="file-size">{formatFileSize(file.size)}</div>
                {result?.error && (
                  <div style={{ color: '#dc3545', fontSize: '0.85rem', marginTop: '0.25rem' }}>
                    错误: {result.error}
                  </div>
                )}
              </div>
              {getStatusBadge(result)}
              <div className="file-actions">
                {result?.status === 'completed' && (
                  <button
                    className="btn btn-download btn-small"
                    onClick={() => handleDownload(file.file_id)}
                  >
                    下载 MD
                  </button>
                )}
                <button
                  className="btn btn-remove btn-small"
                  onClick={() => onRemoveFile(file.file_id)}
                >
                  移除
                </button>
              </div>
            </li>
          );
        })}
      </ul>
    </div>
  );
};
