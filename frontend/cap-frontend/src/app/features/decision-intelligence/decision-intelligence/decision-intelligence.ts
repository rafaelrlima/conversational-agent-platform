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
  HeadcountDepartment,
  TurnoverDepartment,
  SalaryDepartment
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

  get headcountData(): HeadcountDepartment[] {

    if (this.result?.metric !== 'headcount') {
      return [];
    }

    return this.result.data as HeadcountDepartment[];
  }

  get turnoverData(): TurnoverDepartment[] {

    if (this.result?.metric !== 'turnover') {
      return [];
    }

    return this.result.data as TurnoverDepartment[];
  }

  get salaryData(): SalaryDepartment[] {

    if (this.result?.metric !== 'salary_analysis') {
      return [];
    }

    return this.result.data as SalaryDepartment[];
  }

  get totalHeadcount(): number {

    return this.headcountData.reduce(
      (total, department) =>
        total + department.headcount,
      0
    );
  }

  get totalTerminations(): number {

    return this.turnoverData.reduce(
      (total, department) =>
        total + department.terminations,
      0
    );
  }

  get maxTurnover(): number {

    return Math.max(
      0,
      ...this.turnoverData.map(
        department => department.turnover_pct
      )
    );
  }

  get totalSalaryEmployees(): number {

    return this.salaryData.reduce(
      (total, department) =>
        total + department.employees_with_salary,
      0
    );
  }

  get totalMonthlySalary(): number {

    return this.salaryData.reduce(
      (total, department) =>
        total + department.monthly_salary_run_rate_brl,
      0
    );
  }

  get weightedAverageSalary(): number {

    return this.totalSalaryEmployees > 0
      ? this.totalMonthlySalary / this.totalSalaryEmployees
      : 0;
  }

  get maxAverageSalary(): number {

    return Math.max(
      0,
      ...this.salaryData.map(
        department => department.average_monthly_salary_brl
      )
    );
  }

  salaryBarWidth(value: number): number {

    return this.maxAverageSalary > 0
      ? value / this.maxAverageSalary * 100
      : 0;
  }



  headcountBarWidth(value: number): number {

    const max = Math.max(
      0,
      ...this.headcountData.map(
        department => department.headcount
      )
    );

    return max > 0 ? value / max * 100 : 0;
  }

  turnoverBarWidth(value: number): number {

    return this.maxTurnover > 0
      ? value / this.maxTurnover * 100
      : 0;
  }
}