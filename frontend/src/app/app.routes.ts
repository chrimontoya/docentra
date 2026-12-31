import { Routes } from '@angular/router';
import {Login} from './features/auth/pages/login/login';
import {Library} from './features/documents/pages/library/library';
import {authGuard} from './core/auth/auth-guard';

export const routes: Routes = [
  { path: 'login', component: Login },
  {
    path: 'library', component: Library, canActivate: [authGuard],
  }
];
