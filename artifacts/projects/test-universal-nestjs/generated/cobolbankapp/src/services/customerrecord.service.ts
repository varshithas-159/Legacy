import { Injectable } from '@nestjs/common';
import { CreateCustomerrecordDto, UpdateCustomerrecordDto } from '../dto/customerrecord.dto';

@Injectable()
export class CustomerrecordService {
  private items: any[] = [];

  findAll() {
    return this.items;
  }

  findOne(id: string) {
    return this.items.find((item) => item.id === id) || null;
  }

  create(dto: CreateCustomerrecordDto) {
    const item = { id: Date.now().toString(), ...dto, createdAt: new Date() };
    this.items.push(item);
    return item;
  }

  update(id: string, dto: UpdateCustomerrecordDto) {
    const idx = this.items.findIndex((item) => item.id === id);
    if (idx === -1) return null;
    this.items[idx] = { ...this.items[idx], ...dto, updatedAt: new Date() };
    return this.items[idx];
  }

  delete(id: string) {
    this.items = this.items.filter((item) => item.id !== id);
    return { success: true };
  }
}