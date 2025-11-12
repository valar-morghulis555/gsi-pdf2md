import React, { useState } from 'react';
import { FileUpload } from './components/FileUpload';
import { ConverterSelect } from './components/ConverterSelect';
import { ResultDisplay } from './components/ResultDisplay';
import { api } from './api/client';
import type { UploadedFile, ConversionResult } from './types';
import './App.css';

function App() {
  const [files, setFiles] = useState<UploadedFile[]>([]);
  const [results, setResults] = useState<Map<string, ConversionResult>>(new Map());
  const [selectedConverter, setSelectedConverter] = useState<string>('pymupdf');
  const [uploading, setUploading] = useState(false);
  const [converting, setConverting] = useState(false);

  const handleFilesSelected = async (selectedFiles: File[]) => {
    setUploading(true);
    try {
      const uploadedFiles = await api.uploadBatch(selectedFiles);

      const newFiles: UploadedFile[] = uploadedFiles.map((response, index) => ({
        file_id: response.file_id,
        filename: response.filename,
        size: response.size,
        file: selectedFiles[index],
      }));

      setFiles((prev) => [...prev, ...newFiles]);
    } catch (error) {
      console.error('文件上传失败:', error);
      alert('文件上传失败，请重试');
    } finally {
      setUploading(false);
    }
  };

  const handleConvert = async () => {
    if (files.length === 0) {
      alert('请先上传PDF文件');
      return;
    }

    setConverting(true);
    const fileIds = files.map((f) => f.file_id);

    try {
      const response = await api.convertBatch(fileIds, selectedConverter);

      const newResults = new Map(results);
      response.results.forEach((result) => {
        newResults.set(result.file_id, result);
      });

      setResults(newResults);

      if (response.succeeded > 0) {
        alert(`转换完成！成功: ${response.succeeded}, 失败: ${response.failed}`);
      } else {
        alert('所有文件转换失败，请检查文件或尝试其他转换器');
      }
    } catch (error) {
      console.error('转换失败:', error);
      alert('转换失败，请重试');
    } finally {
      setConverting(false);
    }
  };

  const handleRemoveFile = (fileId: string) => {
    setFiles((prev) => prev.filter((f) => f.file_id !== fileId));
    setResults((prev) => {
      const newResults = new Map(prev);
      newResults.delete(fileId);
      return newResults;
    });
  };

  const handleClearAll = () => {
    if (window.confirm('确定要清空所有文件吗？')) {
      setFiles([]);
      setResults(new Map());
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>PDF to Markdown 转换器</h1>
        <p>支持多种转换方式，批量处理PDF文件</p>
      </header>

      <div className="container">
        <FileUpload onFilesSelected={handleFilesSelected} uploading={uploading} />

        <ConverterSelect
          selectedConverter={selectedConverter}
          onConverterChange={setSelectedConverter}
        />

        <ResultDisplay
          files={files}
          results={results}
          onRemoveFile={handleRemoveFile}
        />

        {files.length > 0 && (
          <div style={{ display: 'flex', gap: '1rem', marginTop: '2rem' }}>
            <button
              className="btn btn-primary"
              onClick={handleConvert}
              disabled={converting || files.length === 0}
              style={{ flex: 1 }}
            >
              {converting ? '转换中...' : `转换 ${files.length} 个文件`}
            </button>
            <button
              className="btn btn-secondary"
              onClick={handleClearAll}
              disabled={converting}
            >
              清空所有
            </button>
          </div>
        )}

        {converting && (
          <div className="loading" style={{ marginTop: '2rem' }}>
            <div className="spinner"></div>
            <p>正在转换文件，请稍候...</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
