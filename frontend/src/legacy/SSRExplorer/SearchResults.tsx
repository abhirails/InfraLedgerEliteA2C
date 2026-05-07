import React from 'react';
import { Box, Typography, List, ListItem, ListItemText } from '@mui/material';

interface SearchResultsProps {
  results: any;
  onItemSelect: (item: any) => void;
}

const SearchResults: React.FC<SearchResultsProps> = ({ results }) => {
  return (
    <Box>
      <Typography variant="h6">Search Results</Typography>
      <List>
        {results?.cells?.map((cell: any) => (
          <ListItem key={cell.id}>
            <ListItemText primary={cell.value} secondary={`Row ${cell.row?.row_index}`} />
          </ListItem>
        ))}
      </List>
    </Box>
  );
};

export default SearchResults;
