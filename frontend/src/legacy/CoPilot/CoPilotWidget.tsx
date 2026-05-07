import React, { useState, useEffect, useRef } from 'react';
import {
  Box, Paper, Typography, TextField, Button, IconButton, Avatar, Chip,
  Divider, CircularProgress, Dialog, DialogTitle, DialogContent, MenuItem,
  FormControl, InputLabel, Select
} from '@mui/material';
import {
  Send as SendIcon, Close as CloseIcon, SmartToy as BotIcon,
  Person as UserIcon
} from '@mui/icons-material';
import { aiApi } from '../../services/aiApi';

const CoPilotWidget: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [conversations, setConversations] = useState<any[]>([]);
  const [currentConversation, setCurrentConversation] = useState<number | null>(null);
  const [messages, setMessages] = useState<any[]>([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [type, setType] = useState('general');
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => { if (isOpen) loadConversations(); }, [isOpen]);
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  const loadConversations = async () => {
    try {
      const res = await aiApi.getConversations();
      setConversations(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const startNew = async () => {
    try {
      const res = await aiApi.createConversation({ type, title: `Chat ${new Date().toLocaleTimeString()}` });
      setCurrentConversation(res.data.data.id);
      setMessages([]);
    } catch (e) { console.error(e); }
  };

  const loadConversation = async (id: number) => {
    try {
      const res = await aiApi.getMessages(id);
      setCurrentConversation(id);
      setMessages(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const send = async () => {
    if (!inputMessage.trim() || !currentConversation) return;
    const msg = inputMessage;
    setInputMessage('');
    setMessages(prev => [...prev, { message_type: 'user', content: msg }]);
    setIsLoading(true);
    try {
      const res = await aiApi.sendMessage(currentConversation, msg);
      setMessages(prev => [...prev, res.data.data]);
    } catch (e) { console.error(e); } finally { setIsLoading(false); }
  };

  return (
    <>
      <IconButton onClick={() => setIsOpen(true)} sx={{ position: 'fixed', bottom: 20, right: 20, bgcolor: 'primary.main', color: 'white', '&:hover': { bgcolor: 'primary.dark' } }}>
        <BotIcon />
      </IconButton>
      <Dialog open={isOpen} onClose={() => setIsOpen(false)} fullWidth maxWidth="sm">
        <DialogTitle sx={{ display: 'flex', justifyContent: 'space-between' }}>
          AI CoPilot
          <IconButton onClick={() => setIsOpen(false)}><CloseIcon /></IconButton>
        </DialogTitle>
        <DialogContent sx={{ height: '500px', display: 'flex', flexDirection: 'column' }}>
          {!currentConversation ? (
            <Box sx={{ p: 2, textAlign: 'center' }}>
              <Typography gutterBottom>Start a conversation to get AI assistance</Typography>
              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Type</InputLabel>
                <Select value={type} onChange={e => setType(e.target.value)} label="Type">
                  <MenuItem value="general">General</MenuItem>
                  <MenuItem value="ssr_query">SSR Query</MenuItem>
                  <MenuItem value="estimation">Estimation</MenuItem>
                </Select>
              </FormControl>
              <Button variant="contained" onClick={startNew}>Start Chat</Button>
              <Divider sx={{ my: 2 }} />
              {conversations.map(c => (
                <Paper key={c.id} sx={{ p: 1, mb: 1, cursor: 'pointer' }} onClick={() => loadConversation(c.id)}>
                  <Typography variant="body2">{c.title}</Typography>
                </Paper>
              ))}
            </Box>
          ) : (
            <>
              <Box sx={{ flex: 1, overflowY: 'auto', p: 1 }}>
                {messages.map((m, i) => (
                  <Box key={i} sx={{ display: 'flex', mb: 1, justifyContent: m.message_type === 'user' ? 'flex-end' : 'flex-start' }}>
                    <Paper sx={{ p: 1, bgcolor: m.message_type === 'user' ? 'primary.light' : 'grey.200' }}>
                      <Typography variant="body2">{m.content}</Typography>
                    </Paper>
                  </Box>
                ))}
                {isLoading && <CircularProgress size={20} />}
                <div ref={endRef} />
              </Box>
              <Box sx={{ display: 'flex', mt: 1 }}>
                <TextField fullWidth size="small" value={inputMessage} onChange={e => setInputMessage(e.target.value)} onKeyPress={e => e.key === 'Enter' && send()} />
                <IconButton onClick={send} color="primary"><SendIcon /></IconButton>
              </Box>
            </>
          )}
        </DialogContent>
      </Dialog>
    </>
  );
};

export default CoPilotWidget;
