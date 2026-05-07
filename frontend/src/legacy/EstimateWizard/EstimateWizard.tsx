import React, { useState, useEffect } from 'react';
import {
  Box,
  Stepper,
  Step,
  StepLabel,
  Paper,
  Typography,
  Button,
  Alert,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions
} from '@mui/material';
import { estimateApi } from '../../services/estimateApi';
import { ProjectEstimate, SSRVersion } from '../../types/estimator';
import Step1BasicInfo from './Step1BasicInfo';
import Step2SSRSelection from './Step2SSRSelection';
import Step3BOQBuilder from './Step3BOQBuilder';
import Step4Review from './Step4Review';

const steps = ['Basic Information', 'SSR Selection', 'BOQ Builder', 'Review & Submit'];

const EstimateWizard: React.FC = () => {
  const [activeStep, setActiveStep] = useState(0);
  const [estimate, setEstimate] = useState<Partial<ProjectEstimate>>({});
  const [ssrVersions, setSsrVersions] = useState<SSRVersion[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    loadSSRVersions();
  }, []);

  const loadSSRVersions = async () => {
    try {
      const response = await estimateApi.getSSRVersions();
      setSsrVersions(response.data || []);
    } catch (err: any) {
      setError('Failed to load SSR versions');
    }
  };

  const handleNext = () => {
    setActiveStep((prevStep) => prevStep + 1);
  };

  const handleBack = () => {
    setActiveStep((prevStep) => prevStep - 1);
  };

  const handleBasicInfoSubmit = (data: any) => {
    setEstimate({ ...estimate, ...data });
    handleNext();
  };

  const handleSSRSelection = (ssrVersion: SSRVersion) => {
    setEstimate({ ...estimate, ssr_version: ssrVersion.id });
    handleNext();
  };

  const handleBOQComplete = (boqItems: any[]) => {
    setEstimate({ ...estimate, boq_items: boqItems });
    handleNext();
  };

  const handleSubmitEstimate = async () => {
    try {
      setLoading(true);
      const response = await estimateApi.createEstimate(estimate);
      setSuccess('Estimate created successfully!');
      setEstimate(response.data);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to create estimate');
    } finally {
      setLoading(false);
    }
  };

  const renderStep = () => {
    switch (activeStep) {
      case 0:
        return (
          <Step1BasicInfo
            data={estimate}
            onSubmit={handleBasicInfoSubmit}
            onCancel={() => window.history.back()}
          />
        );
      case 1:
        return (
          <Step2SSRSelection
            versions={ssrVersions}
            onSelect={handleSSRSelection}
            onBack={handleBack}
          />
        );
      case 2:
        return (
          <Step3BOQBuilder
            ssrVersionId={estimate.ssr_version || 0}
            onComplete={handleBOQComplete}
            onBack={handleBack}
          />
        );
      case 3:
        return (
          <Step4Review
            estimate={estimate}
            onSubmit={handleSubmitEstimate}
            onBack={handleBack}
            loading={loading}
          />
        );
      default:
        return <Typography>Unknown step</Typography>;
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h4" gutterBottom>
          Create New Estimate
        </Typography>
        <Stepper activeStep={activeStep} sx={{ mb: 3 }}>
          {steps.map((label) => (
            <Step key={label}>
              <StepLabel>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>

        {error && (
          <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}

        {success && (
          <Alert severity="success" sx={{ mb: 2 }} onClose={() => setSuccess(null)}>
            {success}
          </Alert>
        )}

        {renderStep()}
      </Paper>

      <Dialog open={!!success} onClose={() => setSuccess(null)}>
        <DialogTitle>Estimate Created</DialogTitle>
        <DialogContent>
          <Typography>
            Your estimate has been created successfully. Estimate number: {estimate.estimate_number}
          </Typography>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => window.location.reload()}>Create Another</Button>
          <Button onClick={() => window.location.href = '/estimates'}>View Estimates</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default EstimateWizard;
