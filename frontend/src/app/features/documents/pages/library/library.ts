import {Component, inject, OnInit} from '@angular/core';
import {MatDialog} from '@angular/material/dialog';
import {DynamicDialog} from '../../../../shared/components/dynamic-dialog/dynamic-dialog';
import {ButtonConfig} from '../../../../shared/components/button/button-config';
import {UploadFiles} from '../../components/upload-files/upload-files';

@Component({
  imports: [
  ],
  selector: 'app-library',
  styleUrl: './library.scss',
  templateUrl: './library.html',
})
export class Library implements OnInit {
  readonly dialog = inject(MatDialog);

  ngOnInit() {
    this.dialog.open(DynamicDialog, {
      data: {
        title: 'Library',
        component: UploadFiles,
        actions: [
          {
            label: 'qwrqwe',
            onClick: () => {},
          }
        ] as ButtonConfig[],
      }
    });
  }
}
