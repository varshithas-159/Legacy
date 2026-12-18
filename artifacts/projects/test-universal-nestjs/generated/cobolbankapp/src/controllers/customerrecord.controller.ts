import { Controller, Get, Post, Put, Delete, Body, Param } from '@nestjs/common';
import { CustomerrecordService } from '../services/customerrecord.service';
import { CreateCustomerrecordDto, UpdateCustomerrecordDto } from '../dto/customerrecord.dto';

@Controller('api/customerrecords')
export class CustomerrecordController {
  constructor(private readonly service: CustomerrecordService) {}

  @Get()
  findAll() {
    return this.service.findAll();
  }

  @Get(':id')
  findOne(@Param('id') id: string) {
    return this.service.findOne(id);
  }

  @Post()
  create(@Body() dto: CreateCustomerrecordDto) {
    return this.service.create(dto);
  }

  @Put(':id')
  update(@Param('id') id: string, @Body() dto: UpdateCustomerrecordDto) {
    return this.service.update(id, dto);
  }

  @Delete(':id')
  delete(@Param('id') id: string) {
    return this.service.delete(id);
  }
}