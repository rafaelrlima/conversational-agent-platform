import {
  Component,
  inject,
  ChangeDetectorRef
} from '@angular/core';

import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { DecisionIntelligenceService } from '../services/decision-intelligence.service';

import {
  AnalyticsResponse,
  HeadcountDepartment
} from '../../../models/analytics-response.model';

interface AnalyticsMessage {
  role: 'user' | 'assistant';
  content: string;
}

@Component({
  selector: 'app-decision-intelligence',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule
  ],
  templateUrl: './decision-intelligence.html',
  styleUrl: './decision-intelligence.css'
})
export class DecisionIntelligence {

  private readonly analyticsService =
    inject(DecisionIntelligenceService);

  private readonly cdr =
    inject(ChangeDetectorRef);

  question = '';

  messages: AnalyticsMessage[] = [];

  result: AnalyticsResponse | null = null;

  loading = false;

  error = '';

  ask(): void {

    const question = this.question.trim();

    if (!question || this.loading) {
      return;
    }

    this.messages.push({
      role: 'user',
      content: question
    });

    this.question = '';
    this.loading = true;
    this.error = '';

    this.analyticsService.ask(question).subscribe({

      next: (response: AnalyticsResponse) => {

        this.result = response;

        this.messages.push({
          role: 'assistant',
          content: response.answer
        });

        this.loading = false;
        this.cdr.detectChanges();
      },

      error: (err: unknown) => {

        console.error('Decision Intelligence error:', err);

        this.error =
          'Não foi possível consultar o agente analítico.';

        this.messages.push({
          role: 'assistant',
          content: this.error
        });

        this.loading = false;
        this.cdr.detectChanges();
      }
    });
  }

  get totalHeadcount(): number {

    return this.result?.data.reduce(
      (total: number, department: HeadcountDepartment) =>
        total + department.headcount,
      0
    ) ?? 0;
  }
}