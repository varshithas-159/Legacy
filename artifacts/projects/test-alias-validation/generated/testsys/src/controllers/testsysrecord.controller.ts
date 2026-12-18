import { Controller, Get, Post, Put, Delete, Body, Param } from '@nestjs/common';
import { TestsysrecordService } from '../services/testsysrecord.service';
import { CreateTestsysrecordDto, UpdateTestsysrecordDto } from '../dto/testsysrecord.dto';

@Controller('api/testsysrecords')
export class TestsysrecordController {
  constructor(private readonly service: TestsysrecordService) {}

  @Get()
  findAll() {
    return this.service.findAll();
  }

  @Get(':id')
  findOne(@Param('id') id: string) {
    return this.service.findOne(id);
  }

  @Post()
  create(@Body() dto: CreateTestsysrecordDto) {
    return this.service.create(dto);
  }

  @Put(':id')
  update(@Param('id') id: string, @Body() dto: UpdateTestsysrecordDto) {
    return this.service.update(id, dto);
  }

  @Delete(':id')
  delete(@Param('id') id: string) {
    return this.service.delete(id);
  }
}