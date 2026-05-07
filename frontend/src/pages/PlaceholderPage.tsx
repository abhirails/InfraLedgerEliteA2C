import React from 'react';
import { Box, Typography, Card, CardContent } from '@mui/material';
import PageHeader from '../components/common/PageHeader';

const PlaceholderPage: React.FC<{ title: string }> = ({ title }) => (
  <Box>
    <PageHeader title={title} />
    <Card variant="outlined">
      <CardContent>
        <Typography variant="body2" color="text.secondary">
          The {title} module is currently under development. Please check back later.
        </Typography>
      </CardContent>
    </Card>
  </Box>
);

export default PlaceholderPage;
