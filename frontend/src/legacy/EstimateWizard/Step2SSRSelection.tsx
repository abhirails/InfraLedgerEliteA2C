import React from "react";
import {
  Box, Button, Typography, List, ListItemButton, ListItemText, Paper,
} from "@mui/material";
import { SSRVersion } from "../../types/estimator";

interface Step2SSRSelectionProps {
  versions: SSRVersion[];
  onSelect: (version: SSRVersion) => void;
  onBack: () => void;
}

const Step2SSRSelection: React.FC<Step2SSRSelectionProps> = ({
  versions,
  onSelect,
  onBack,
}) => (
  <Box>
    <Typography variant="h6" gutterBottom>
      Select SSR Version
    </Typography>
    <Paper sx={{ maxHeight: 400, overflow: "auto", mb: 3 }}>
      <List>
        {versions.map((version) => (
          <ListItemButton
            key={version.id}
            onClick={() => onSelect(version)}
          >
            <ListItemText
              primary={version.name}
              secondary={`Version ${version.version_number}`}
            />
          </ListItemButton>
        ))}
        {versions.length === 0 && (
          <ListItemButton disabled>
            <ListItemText primary="No SSR versions available" />
          </ListItemButton>
        )}
      </List>
    </Paper>
    <Box sx={{ display: "flex", justifyContent: "space-between" }}>
      <Button onClick={onBack}>Back</Button>
    </Box>
  </Box>
);

export default Step2SSRSelection;
