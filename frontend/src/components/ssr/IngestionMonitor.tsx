import React, { useEffect, useRef } from 'react';
import {
  Box,
  Typography,
  IconButton,
  Tooltip,
  Paper,
} from '@mui/material';
import {
  ContentCopy as CopyIcon,
  Terminal as TerminalIcon,
  FiberManualRecord as DotIcon,
} from '@mui/icons-material';
import type { LogEntry } from '../../types/ssr';

interface IngestionMonitorProps {
  logs: LogEntry[];
  status: string;
}

const IngestionMonitor: React.FC<IngestionMonitorProps> = ({ logs, status }) => {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [logs]);

  const copyToClipboard = () => {
    const text = logs
      .map((l) => `[${l.timestamp}] ${l.level}: ${l.message}`)
      .join('\n');
    navigator.clipboard.writeText(text);
  };

  const getLevelColor = (level: string) => {
    switch (level) {
      case 'ERROR':
        return '#ff4444';
      case 'WARNING':
        return '#ffbb33';
      case 'SUCCESS':
        return '#00c851';
      default:
        return '#33b5e5';
    }
  };

  return (
    <Paper
      elevation={0}
      sx={{
        bgcolor: '#1e1e1e',
        color: '#d4d4d4',
        fontFamily: 'Consolas, Monaco, "Andale Mono", "Ubuntu Mono", monospace',
        fontSize: '0.85rem',
        borderRadius: 1,
        overflow: 'hidden',
        border: '1px solid #333',
        display: 'flex',
        flexDirection: 'column',
        height: 300,
      }}
    >
      <Box
        sx={{
          bgcolor: '#333',
          px: 1.5,
          py: 0.75,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <TerminalIcon sx={{ fontSize: 16, color: '#999' }} />
          <Typography variant="caption" sx={{ color: '#999', fontWeight: 'bold', letterSpacing: 0.5 }}>
            SSR INGESTION MONITOR v1.0
          </Typography>
          {status === 'processing' && (
            <DotIcon
              sx={{
                fontSize: 12,
                color: '#00c851',
                animation: 'pulse 1.5s infinite',
                '@keyframes pulse': {
                  '0%': { opacity: 1 },
                  '50%': { opacity: 0.3 },
                  '100%': { opacity: 1 },
                },
              }}
            />
          )}
        </Box>
        <Tooltip title="Copy Logs">
          <IconButton size="small" onClick={copyToClipboard} sx={{ color: '#999' }}>
            <CopyIcon sx={{ fontSize: 16 }} />
          </IconButton>
        </Tooltip>
      </Box>

      <Box
        ref={scrollRef}
        sx={{
          flex: 1,
          overflowY: 'auto',
          p: 1.5,
          '&::-webkit-scrollbar': { width: 6 },
          '&::-webkit-scrollbar-thumb': { bgcolor: '#444', borderRadius: 3 },
        }}
      >
        {logs.length === 0 && (
          <Typography variant="caption" sx={{ color: '#666', fontStyle: 'italic' }}>
            Waiting for process initialization...
          </Typography>
        )}
        {logs.map((log, i) => (
          <Box key={i} sx={{ mb: 0.5, display: 'flex', gap: 1.5 }}>
            <Typography
              component="span"
              sx={{ color: '#569cd6', minWidth: 85, flexShrink: 0, fontSize: 'inherit' }}
            >
              [{log.timestamp}]
            </Typography>
            <Typography
              component="span"
              sx={{
                color: getLevelColor(log.level),
                fontWeight: 'bold',
                minWidth: 65,
                flexShrink: 0,
                fontSize: 'inherit',
              }}
            >
              {log.level}
            </Typography>
            <Typography component="span" sx={{ color: '#d4d4d4', fontSize: 'inherit' }}>
              {log.message}
            </Typography>
          </Box>
        ))}
        {status === 'processing' && (
          <Box sx={{ display: 'flex', gap: 1.5 }}>
            <Typography component="span" sx={{ color: '#666', fontSize: 'inherit' }}>
              _
            </Typography>
          </Box>
        )}
      </Box>
    </Paper>
  );
};

export default IngestionMonitor;
