import React, { useEffect, useState } from 'react';
import { api } from '../api/client';
import type { ConverterInfo } from '../types';

interface ConverterSelectProps {
  selectedConverter: string;
  onConverterChange: (converter: string) => void;
}

export const ConverterSelect: React.FC<ConverterSelectProps> = ({
  selectedConverter,
  onConverterChange,
}) => {
  const [converters, setConverters] = useState<ConverterInfo[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadConverters();
  }, []);

  const loadConverters = async () => {
    try {
      const data = await api.getConverters();
      setConverters(data);
      // 默认选择第一个转换器
      if (data.length > 0 && !selectedConverter) {
        onConverterChange(data[0].name);
      }
    } catch (error) {
      console.error('加载转换器失败:', error);
      alert('加载转换器失败，请刷新页面重试');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="converter-section">
        <div className="loading">
          <div className="spinner"></div>
          <p>加载转换器...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="converter-section">
      <h3>选择转换器</h3>
      <div className="converter-grid">
        {converters.map((converter) => (
          <div
            key={converter.name}
            className={`converter-card ${
              selectedConverter === converter.name ? 'selected' : ''
            }`}
            onClick={() => onConverterChange(converter.name)}
          >
            <h4>{converter.display_name}</h4>
            <p>{converter.description}</p>
            <ul className="converter-features">
              {converter.features.map((feature, index) => (
                <li key={index}>{feature}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
};
