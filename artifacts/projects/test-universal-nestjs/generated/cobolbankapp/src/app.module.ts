import { Module } from '@nestjs/common';
import { AppController } from './controllers/app.controller';
import { AppService } from './services/app.service';
import { CustomerrecordController } from './controllers/customerrecord.controller';
import { CustomerrecordService } from './services/customerrecord.service';
import { TransactionlogController } from './controllers/transactionlog.controller';
import { TransactionlogService } from './services/transactionlog.service';
import { AccountmasterController } from './controllers/accountmaster.controller';
import { AccountmasterService } from './services/accountmaster.service';
import { CustomerController } from './controllers/customer.controller';
import { CustomerService } from './services/customer.service';
import { AccountController } from './controllers/account.controller';
import { AccountService } from './services/account.service';
import { TransactionController } from './controllers/transaction.controller';
import { TransactionService } from './services/transaction.service';
import { ServicesService } from './services/services.service';
import { BankingserviceService } from './services/bankingservice.service';
import { ActionsController } from './controllers/actions.controller';

@Module({
  imports: [],
  controllers: [AppController, CustomerrecordController, TransactionlogController, AccountmasterController, CustomerController, AccountController, TransactionController, ActionsController],
  providers: [AppService, CustomerrecordService, TransactionlogService, AccountmasterService, CustomerService, AccountService, TransactionService, ServicesService, BankingserviceService],
})
export class AppModule {}