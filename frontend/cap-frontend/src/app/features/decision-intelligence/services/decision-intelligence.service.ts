import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { AnalyticsResponse } from '../../../models/analytics-response.model';

@Injectable({
  providedIn: 'root'
})
export class DecisionIntelligenceService {

  private readonly http = inject(HttpClient);

  private readonly apiUrl =
    'http://localhost:8000/api/v1/analytics/ask';

  ask(question: string): Observable<AnalyticsResponse> {
    return this.http.post<AnalyticsResponse>(
      this.apiUrl,
      { question }
    );
  }
}
