import { HttpClient } from "@angular/common/http";
import {inject, Service } from '@angular/core';
import { Observable } from "rxjs";
import {LoginResponse} from '../models/login-response';

@Service()
export class AuthService {
  readonly httpClient = inject(HttpClient);
  readonly apiUrl: string = "http://localhost:8000";
  readonly suffix: string = "/auth";

  login(username: string, password: string) : Observable<LoginResponse> {
    return this.httpClient.post<LoginResponse>(`${this.apiUrl + this.suffix}/login`, { username, password });
  }

  saveToken(token: string){
    sessionStorage.setItem("token", token);
  }

  clearToken(){
    sessionStorage.removeItem("token");
  }

  getAuthToken(){
    return sessionStorage.getItem("token");
  }

}
