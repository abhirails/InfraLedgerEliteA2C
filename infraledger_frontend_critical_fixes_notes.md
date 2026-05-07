# Frontend Critical Fixes Patch Notes

Based on the uploaded comprehensive frontend review.

## Fixes included

1. CoPilot conversation creation race
   - Uses local `activeConversationId` after createConversation().
   - Prevents `/ai/conversations/null/send_message/`.

2. Auth refresh queue memory leak
   - `processQueue(null, null)` now always resolves queued promises instead of hanging forever.

3. API env mismatch
   - `.env.example` now defines `VITE_API_BASE_URL`.
   - `apiClient.ts` accepts both `VITE_API_BASE_URL` and legacy `VITE_API_URL`.

4. Safer API response unwrap
   - `handleApiResponse<T>()` now handles unknown objects safely and checks key existence.

5. Error boundary
   - Adds `components/common/ErrorBoundary.tsx`.
   - Wraps `AppRoutes` so runtime component errors do not white-screen the entire app.

6. Topbar SPA routing
   - Replaces raw `href` links with React Router `RouterLink`.

7. Sidebar mobile close on route change
   - Closes the drawer when route changes by browser back/forward or programmatic navigation.

8. Excel column naming
   - Fixes A...Z, AA, AB, AC instead of A...Z, A1, B1.

9. PDF original image lazy loading
   - Adds `loading="lazy"` to reduce memory pressure.

## Not included deliberately

### ExcelWorkspace full div-grid rewrite
The review correctly says the current MUI Table + absolute/flex rows is structurally wrong, but that fix is large and risky. I only included the safe column-name fix here. Do the grid rewrite as a separate component-level refactor.

### SSRUploadPage async chain rewrite
This requires the full current upload page code. Apply after confirming function names and mutation structure.

### EstimateWizard bulk BOQ endpoint
This requires backend API support; do not patch frontend-only.

## Apply

```bash
cd ~/ZAI/Z3.1
git apply infraledger_frontend_critical_fixes.patch
```

## Verify

```bash
cd frontend
npm run build
npm run lint
```
