import { Controller, Get, Post, Put, Delete, Body, Param } from '@nestjs/common';
import { AccountmasterService } from '../services/accountmaster.service';
import { CreateAccountmasterDto, UpdateAccountmasterDto } from '../dto/accountmaster.dto';

@Controller('api/accountmasters')
export class AccountmasterController {
  constructor(private readonly service: AccountmasterService) {}

  @Get()
  findAll() {
    return this.service.findAll();
  }

  @Get(':id')
  findOne(@Param('id') id: string) {
    return this.service.findOne(id);
  }

  @Post()
  create(@Body() dto: CreateAccountmasterDto) {
    return this.service.create(dto);
  }

  @Put(':id')
  update(@Param('id') id: string, @Body() dto: UpdateAccountmasterDto) {
    return this.service.update(id, dto);
  }

  @Delete(':id')
  delete(@Param('id') id: string) {
    return this.service.delete(id);
  }
}