import axios from 'axios';
import type {
  FileUploadResponse,
  ConverterInfo,
  ConversionResult,
  BatchConversionResponse,
} from '../types';

const API_BASE_URL = '/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const api = {
  // 上传单个文件
  uploadFile: async (file: File): Promise<FileUploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await apiClient.post<FileUploadResponse>(
      '/files/upload',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    return response.data;
  },

  // 批量上传文件
  uploadBatch: async (files: File[]): Promise<FileUploadResponse[]> => {
    const formData = new FormData();
    files.forEach((file) => {
      formData.append('files', file);
    });

    const response = await apiClient.post<FileUploadResponse[]>(
      '/files/upload-batch',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    return response.data;
  },

  // 转换单个文件
  convertFile: async (
    fileId: string,
    converter: string
  ): Promise<ConversionResult> => {
    const response = await apiClient.post<ConversionResult>(
      '/convert/convert',
      {
        file_id: fileId,
        converter: converter,
      }
    );
    return response.data;
  },

  // 批量转换文件
  convertBatch: async (
    fileIds: string[],
    converter: string
  ): Promise<BatchConversionResponse> => {
    const response = await apiClient.post<BatchConversionResponse>(
      '/convert/convert-batch',
      {
        file_ids: fileIds,
        converter: converter,
      }
    );
    return response.data;
  },

  // 下载Markdown文件
  downloadMarkdown: (fileId: string): string => {
    return `${API_BASE_URL}/convert/download/${fileId}`;
  },

  // 获取可用的转换器列表
  getConverters: async (): Promise<ConverterInfo[]> => {
    const response = await apiClient.get<ConverterInfo[]>(
      '/convert/converters'
    );
    return response.data;
  },
};
