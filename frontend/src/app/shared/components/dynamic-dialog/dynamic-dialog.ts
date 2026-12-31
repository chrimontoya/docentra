import {Component, inject} from '@angular/core';
import {MAT_DIALOG_DATA, MatDialogModule} from '@angular/material/dialog';
import {Button} from '../button/button';
import {NgComponentOutlet} from '@angular/common';

@Component({
  imports: [MatDialogModule, Button, NgComponentOutlet],
  selector: 'app-dynamic-dialog',
  styleUrl: './dynamic-dialog.scss',
  templateUrl: './dynamic-dialog.html',
})
export class DynamicDialog {
  readonly data = inject<any>(MAT_DIALOG_DATA);

}
