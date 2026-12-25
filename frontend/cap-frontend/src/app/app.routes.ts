import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: 'decision-intelligence',
    loadComponent: () =>
      import(
        './features/decision-intelligence/decision-intelligence/decision-intelligence'
      ).then(m => m.DecisionIntelligence)
  }
];