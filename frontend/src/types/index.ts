export interface FileUploadResponse {
  file_id: string;
  filename: string;
  size: number;
  message: string;
}

export interface ConverterInfo {
  name: string;
  display_name: string;
  description: string;
  features: string[];
}

export interface ConversionResult {
  file_id: string;
  filename: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  markdown_content?: string;
  error?: string;
  converter_used: string;
}

export interface BatchConversionResponse {
  total: number;
  succeeded: number;
  failed: number;
  results: ConversionResult[];
}

export interface UploadedFile {
  file_id: string;
  filename: string;
  size: number;
  file: File;
}
