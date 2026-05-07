import React from 'react';
import { Box, TextField, Button, Grid, MenuItem } from '@mui/material';

interface Step1BasicInfoProps {
  data: any;
  onSubmit: (data: any) => void;
  onCancel: () => void;
}

const Step1BasicInfo: React.FC<Step1BasicInfoProps> = ({ data, onSubmit, onCancel }) => {
  const [formData, setFormData] = React.useState({
    title: data.title || '',
    location: data.location || '',
    department: data.department || '',
    estimate_type: data.estimate_type || 'Original',
    funding_source: data.funding_source || '',
    scheme: data.scheme || '',
    remarks: data.remarks || ''
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  return (
    <Box component="form" onSubmit={(e) => { e.preventDefault(); onSubmit(formData); }}>
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <TextField name="title" label="Estimate Title" fullWidth value={formData.title} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="location" label="Location" fullWidth value={formData.location} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="department" label="Department" fullWidth value={formData.department} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="estimate_type" label="Estimate Type" select fullWidth value={formData.estimate_type} onChange={handleChange}>
            <MenuItem value="Original">Original</MenuItem>
            <MenuItem value="Revised">Revised</MenuItem>
            <MenuItem value="Supplementary">Supplementary</MenuItem>
          </TextField>
        </Grid>
        <Grid item xs={6}>
          <TextField name="funding_source" label="Funding Source" fullWidth value={formData.funding_source} onChange={handleChange} />
        </Grid>
        <Grid item xs={12}>
          <TextField name="remarks" label="Remarks" multiline rows={3} fullWidth value={formData.remarks} onChange={handleChange} />
        </Grid>
      </Grid>
      <Box sx={{ mt: 3, display: 'flex', justifyContent: 'space-between' }}>
        <Button onClick={onCancel}>Cancel</Button>
        <Button type="submit" variant="contained">Next</Button>
      </Box>
    </Box>
  );
};

export default Step1BasicInfo;
