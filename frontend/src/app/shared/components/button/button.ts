import {Component, input} from '@angular/core';
import {ButtonConfig} from './button-config';
import {MatButtonModule} from '@angular/material/button';

@Component({
  imports: [MatButtonModule],
  selector: 'app-button',
  styleUrl: './button.scss',
  templateUrl: './button.html',
})
export class Button {
  readonly config = input.required<ButtonConfig>();
}
