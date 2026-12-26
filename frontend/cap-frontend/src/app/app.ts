import {
  Component,
  ChangeDetectorRef,
  AfterViewInit,
  inject,
  ElementRef,
  ViewChild,
  OnDestroy
} from '@angular/core';

import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import {
  Router,
  RouterOutlet,
  RouterLink,
  NavigationEnd
} from '@angular/router';

import { filter, Subscription } from 'rxjs';

import { ChatService } from './chat.service';

import { Message } from './models/message.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule,
    RouterOutlet,
    RouterLink
  ],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements AfterViewInit, OnDestroy {

  @ViewChild('chatWindow')
  chatWindow!: ElementRef;

  private readonly chatService = inject(ChatService);

  private readonly cdr = inject(ChangeDetectorRef);

  readonly router = inject(Router);

  private routerSubscription: Subscription;

  isDecisionIntelligence = false;

  message = '';

  loading = false;

  messages: Message[] = [];

  sessionId = crypto.randomUUID();

  constructor() {

    this.isDecisionIntelligence =
      this.router.url.startsWith('/decision-intelligence');

    this.routerSubscription = this.router.events
      .pipe(
        filter(
          (event): event is NavigationEnd =>
            event instanceof NavigationEnd
        )
      )
      .subscribe(event => {

        this.isDecisionIntelligence =
          event.urlAfterRedirects.startsWith(
            '/decision-intelligence'
          );

        this.cdr.detectChanges();
      });
  }

  ngAfterViewInit(): void {
    this.cdr.detectChanges();
  }

  ngOnDestroy(): void {
    this.routerSubscription.unsubscribe();
  }

  send(): void {

    if (!this.message.trim() || this.loading) {
      return;
    }

    const question = this.message;

    this.messages.push({
      role: 'user',
      content: question,
      timestamp: new Date()
    });

    this.message = '';

    this.loading = true;

    this.cdr.detectChanges();

    this.scrollToBottom();

    this.chatService
      .sendMessage(
        this.sessionId,
        question
      )
      .subscribe({

        next: (result) => {

          this.messages.push({
            role: 'assistant',
            content: result.response,
            timestamp: new Date()
          });

          this.loading = false;

          this.cdr.detectChanges();

          this.scrollToBottom();
        },

        error: (error) => {

          console.error(
            'Conversational Agent error:',
            error
          );

          this.messages.push({
            role: 'assistant',
            content: 'Error communicating with AI.',
            timestamp: new Date()
          });

          this.loading = false;

          this.cdr.detectChanges();

          this.scrollToBottom();
        }
      });
  }

  private scrollToBottom(): void {

    setTimeout(() => {

      if (this.chatWindow) {

        this.chatWindow.nativeElement.scrollTop =
          this.chatWindow.nativeElement.scrollHeight;
      }

    }, 50);
  }

  newConversation(): void {

    this.sessionId = crypto.randomUUID();

    this.messages = [];
  }
}