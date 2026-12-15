# Frontend dashboard guide

The dashboard is a React + TypeScript application built with Vite. Its source is under `frontend/src`.

## Main modules

| Module | Responsibility |
|---|---|
| `App.tsx` | Routes, dashboard state, run controls, health polling, and page composition |
| `api.ts` | Typed HTTP calls, API base URL, and admin-token header |
| `useEvents.ts` | Live EventSource subscription and timed replay |
| `reduce.ts` | Pure event-to-view-model reducer shared by live and replay modes |
| `types.ts` | Frontend event and dashboard data types |
| `components.tsx` | Charts, feed, patch history, held-out evaluation, and containment lab UI |
| `docs.tsx` | In-app documentation content |
| `sample.ts` | Static sample run for exploring the interface without a live run |

## Data flow

The backend emits ordered `LoopEvent` records. `useEvents` obtains them either from the SSE endpoint or from the replay endpoint. The pure `reduce(events)` function converts the event list into the dashboard model consumed by the UI.

Keeping the reducer pure is intentional: the same event sequence should produce the same view in live and replay modes. When adding a new event type, update the shared types, reducer, and relevant tests together.

## Local development

```bash
cd frontend
npm ci
npm run dev
```

The Vite development server uses the repository's Vite configuration. By default, the API helper uses same-origin requests; set `VITE_API_BASE` only when the backend is served from a different origin.

## Validation

```bash
cd frontend
npm test
npm run build
```

The build script runs TypeScript checking before the Vite production build. The test script runs Vitest.

## Adding dashboard behaviour

1. Confirm the backend event or endpoint contract before changing the UI.
2. Add or update the TypeScript type.
3. Update `reduce.ts` if the new data changes the event-derived model.
4. Add reducer tests for normal, missing, and out-of-order/duplicate event cases where relevant.
5. Add UI behaviour in the appropriate component.
6. Run the frontend tests and production build.

Do not treat the sample run as live benchmark evidence. Make the source/mode visible whenever a user could confuse replayed or sample data with a live run.