import { Controller, Get, Post, Put, Delete, Body } from '@nestjs/common';

@Controller('api')
export class ActionsController {
  @Post('api/testsys_records/{code}')
  async get_testsysrecord(@Body() body: any) {
    // Behavioral handler for legacy endpoint: get_testsysrecord
    return { status: 'success', operation: 'get_testsysrecord', result: body };
  }
  @Post('api/testsys_records')
  async list_testsys_records(@Body() body: any) {
    // Behavioral handler for legacy endpoint: list_testsys_records
    return { status: 'success', operation: 'list_testsys_records', result: body };
  }
  @Post('api/testsys_records')
  async create_testsysrecord(@Body() body: any) {
    // Behavioral handler for legacy endpoint: create_testsysrecord
    return { status: 'success', operation: 'create_testsysrecord', result: body };
  }
}