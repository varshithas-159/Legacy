import { Injectable } from '@nestjs/common';
import { CreateTransactionlogDto, UpdateTransactionlogDto } from '../dto/transactionlog.dto';

@Injectable()
export class TransactionlogService {
  private items: any[] = [];

  findAll() {
    return this.items;
  }

  findOne(id: string) {
    return this.items.find((item) => item.id === id) || null;
  }

  create(dto: CreateTransactionlogDto) {
    const item = { id: Date.now().toString(), ...dto, createdAt: new Date() };
    this.items.push(item);
    return item;
  }

  update(id: string, dto: UpdateTransactionlogDto) {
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