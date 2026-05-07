import React, { useState } from "react";
import {
  Box, Paper, Typography, Button, Table, TableBody,
  TableCell, TableContainer, TableHead, TableRow,
  TextField, IconButton, Dialog, DialogTitle,
  DialogContent, DialogActions, List, ListItemButton,
  ListItemText, Alert,
} from "@mui/material";
import {
  Add as AddIcon, Search as SearchIcon, Delete as DeleteIcon,
} from "@mui/icons-material";
import { estimateApi } from "../../services/estimateApi";
import { BOQItem } from "../../types/estimator";

interface Step3BOQBuilderProps {
  ssrVersionId: number;
  onComplete: (items: BOQItem[]) => void;
  onBack: () => void;
}

const Step3BOQBuilder: React.FC<Step3BOQBuilderProps> = ({
  ssrVersionId,
  onComplete,
  onBack,
}) => {
  const [boqItems, setBoqItems] = useState<BOQItem[]>([]);
  const [searchDialogOpen, setSearchDialogOpen] = useState(false);
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [searchQuery, setSearchQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearchSSR = async () => {
    try {
      setLoading(true);
      const response = await estimateApi.searchSSRItems(searchQuery, {
        ssr_version: ssrVersionId,
      });
      setSearchResults(response.data || []);
    } catch {
      setError("Search failed");
    } finally {
      setLoading(false);
    }
  };

  const addSSRItem = (ssrItem: any) => {
    const newItem: BOQItem = {
      item_number: `${boqItems.length + 1}`,
      description: ssrItem.description,
      unit: ssrItem.unit,
      rate: ssrItem.rate,
      quantity: 1,
      total_amount: ssrItem.rate,
      is_ssr_based: true,
      ssr_item: ssrItem.id,
    };
    setBoqItems([...boqItems, newItem]);
    setSearchDialogOpen(false);
    setSearchQuery("");
  };

  const addManualItem = () => {
    setBoqItems([
      ...boqItems,
      {
        item_number: `${boqItems.length + 1}`,
        description: "",
        unit: "",
        rate: 0,
        quantity: 1,
        total_amount: 0,
        is_ssr_based: false,
      },
    ]);
  };

  const updateItem = (index: number, field: string, value: any) => {
    const updated = [...boqItems];
    updated[index] = { ...updated[index], [field]: value };
    if (field === "rate" || field === "quantity") {
      updated[index].total_amount =
        (updated[index].rate || 0) * (updated[index].quantity || 0);
    }
    setBoqItems(updated);
  };

  const deleteItem = (index: number) => {
    setBoqItems(boqItems.filter((_, i) => i !== index));
  };

  const totalAmount = boqItems.reduce(
    (acc, item) => acc + (item.total_amount || 0),
    0
  );

  return (
    <Box>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
          {error}
        </Alert>
      )}

      <Box sx={{ mb: 2, display: "flex", justifyContent: "space-between" }}>
        <Typography variant="h6">BOQ Items</Typography>
        <Box>
          <Button
            startIcon={<AddIcon />}
            onClick={() => setSearchDialogOpen(true)}
            sx={{ mr: 1 }}
          >
            Add from SSR
          </Button>
          <Button startIcon={<AddIcon />} onClick={addManualItem}>
            Add Manual Item
          </Button>
        </Box>
      </Box>

      <TableContainer component={Paper} sx={{ mb: 3 }}>
        <Table size="small">
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              <TableCell>Description</TableCell>
              <TableCell>Unit</TableCell>
              <TableCell>Rate</TableCell>
              <TableCell>Qty</TableCell>
              <TableCell>Total</TableCell>
              <TableCell />
            </TableRow>
          </TableHead>
          <TableBody>
            {boqItems.map((item, index) => (
              <TableRow key={index}>
                <TableCell>{item.item_number}</TableCell>
                <TableCell>
                  <TextField
                    fullWidth
                    size="small"
                    value={item.description}
                    onChange={(e) =>
                      updateItem(index, "description", e.target.value)
                    }
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    size="small"
                    value={item.unit}
                    onChange={(e) => updateItem(index, "unit", e.target.value)}
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    type="number"
                    size="small"
                    value={item.rate}
                    onChange={(e) =>
                      updateItem(index, "rate", parseFloat(e.target.value) || 0)
                    }
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    type="number"
                    size="small"
                    value={item.quantity}
                    onChange={(e) =>
                      updateItem(
                        index,
                        "quantity",
                        parseFloat(e.target.value) || 0
                      )
                    }
                  />
                </TableCell>
                <TableCell>{(item.total_amount || 0).toFixed(2)}</TableCell>
                <TableCell>
                  <IconButton onClick={() => deleteItem(index)} color="error">
                    <DeleteIcon />
                  </IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Typography variant="h6" sx={{ textAlign: "right", mb: 3 }}>
        Total: {totalAmount.toFixed(2)}
      </Typography>

      <Box sx={{ display: "flex", justifyContent: "space-between" }}>
        <Button onClick={onBack}>Back</Button>
        <Button variant="contained" onClick={() => onComplete(boqItems)}>
          Next
        </Button>
      </Box>

      <Dialog
        open={searchDialogOpen}
        onClose={() => setSearchDialogOpen(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>Search SSR</DialogTitle>
        <DialogContent>
          <Box sx={{ display: "flex", mt: 1 }}>
            <TextField
              fullWidth
              size="small"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search..."
              onKeyDown={(e) => e.key === "Enter" && handleSearchSSR()}
            />
            <Button onClick={handleSearchSSR} sx={{ ml: 1 }} disabled={loading}>
              <SearchIcon />
            </Button>
          </Box>
          <List>
            {searchResults.map((item) => (
              <ListItemButton
                key={item.id}
                onClick={() => addSSRItem(item)}
              >
                <ListItemText
                  primary={item.item_code}
                  secondary={item.description}
                />
                <Typography>
                  {item.rate} / {item.unit}
                </Typography>
              </ListItemButton>
            ))}
          </List>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setSearchDialogOpen(false)}>Close</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Step3BOQBuilder;
