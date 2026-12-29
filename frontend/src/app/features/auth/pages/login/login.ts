import {Component, inject} from '@angular/core';
import {FormGroup, ReactiveFormsModule} from "@angular/forms";
import {LOGIN_FIELDS} from './login-fields.config';
import {createFormControl} from '../../../../shared/forms/create-form-controls';
import {MatInputModule} from '@angular/material/input';
import {MatFormFieldModule} from '@angular/material/form-field';
import {FormsModule} from '@angular/forms';
import {MatButtonModule} from '@angular/material/button';
import {AuthService} from '../../services/auth-service';


@Component({
  imports: [
    FormsModule,
    MatFormFieldModule,
    MatInputModule,
    ReactiveFormsModule,
    MatButtonModule
  ],
  selector: 'app-login',
  styleUrl: './login.scss',
  templateUrl: './login.html',
})
export class Login {
  readonly fields = LOGIN_FIELDS;
  readonly form: FormGroup = new FormGroup({});
  readonly authService = inject(AuthService);

  constructor() {
    createFormControl(this.form, this.fields);
  }

  submit() {
    if (this.form.invalid){
      this.form.markAllAsTouched();
      return;
    }

    const {username, password} = this.form.getRawValue();

    this.authService
      .login(username, password)
      .subscribe({
        next: result => {
          this.authService.saveToken(result.accessToken);
        }
      });
  }
}
