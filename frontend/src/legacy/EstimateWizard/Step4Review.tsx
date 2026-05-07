import React from "react";
import {
  Box, Button, Typography, Paper, Grid, Divider,
} from "@mui/material";

interface Step4ReviewProps {
  estimate: any;
  onSubmit: () => void;
  onBack: () => void;
  loading: boolean;
}

const Step4Review: React.FC<Step4ReviewProps> = ({
  estimate,
  onSubmit,
  onBack,
  loading,
}) => (
  <Box>
    <Typography variant="h6" gutterBottom>
      Review Estimate
    </Typography>
    <Paper sx={{ p: 2, mb: 3 }}>
      <Grid container spacing={2}>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Title</Typography>
          <Typography>{estimate.title}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Department</Typography>
          <Typography>{estimate.department}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Location</Typography>
          <Typography>{estimate.location}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Type</Typography>
          <Typography>{estimate.estimate_type}</Typography>
        </Grid>
      </Grid>

      <Divider sx={{ my: 2 }} />

      <Typography variant="subtitle1" gutterBottom>
        BOQ Summary
      </Typography>
      <Typography>
        Total Items: {estimate.boq_items?.length || 0}
      </Typography>
      <Typography variant="h6" color="primary">
        Estimated Amount:{" "}
        {estimate.boq_items
          ?.reduce(
            (acc: number, item: any) => acc + (item.total_amount || 0),
            0
          )
          .toFixed(2)}
      </Typography>
    </Paper>

    <Box sx={{ display: "flex", justifyContent: "space-between" }}>
      <Button onClick={onBack}>Back</Button>
      <Button
        variant="contained"
        color="success"
        onClick={onSubmit}
        disabled={loading}
      >
        {loading ? "Submitting..." : "Confirm & Create Estimate"}
      </Button>
    </Box>
  </Box>
);

export default Step4Review;
