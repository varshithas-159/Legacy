import { Module } from '@nestjs/common';
import { AppController } from './controllers/app.controller';
import { AppService } from './services/app.service';
import { TestsysrecordController } from './controllers/testsysrecord.controller';
import { TestsysrecordService } from './services/testsysrecord.service';
import { CustomdomainserviceService } from './services/customdomainservice.service';
import { ActionsController } from './controllers/actions.controller';

@Module({
  imports: [],
  controllers: [AppController, TestsysrecordController, ActionsController],
  providers: [AppService, TestsysrecordService, CustomdomainserviceService],
})
export class AppModule {}