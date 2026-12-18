import { Controller, Get, Post, Put, Delete, Body, Param } from '@nestjs/common';
import { TransactionlogService } from '../services/transactionlog.service';
import { CreateTransactionlogDto, UpdateTransactionlogDto } from '../dto/transactionlog.dto';

@Controller('api/transactionlogs')
export class TransactionlogController {
  constructor(private readonly service: TransactionlogService) {}

  @Get()
  findAll() {
    return this.service.findAll();
  }

  @Get(':id')
  findOne(@Param('id') id: string) {
    return this.service.findOne(id);
  }

  @Post()
  create(@Body() dto: CreateTransactionlogDto) {
    return this.service.create(dto);
  }

  @Put(':id')
  update(@Param('id') id: string, @Body() dto: UpdateTransactionlogDto) {
    return this.service.update(id, dto);
  }

  @Delete(':id')
  delete(@Param('id') id: string) {
    return this.service.delete(id);
  }
}