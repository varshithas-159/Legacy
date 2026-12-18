<?php

namespace App\Services;

use App\Models\Transaction;
use Illuminate\Database\Eloquent\Collection;

class TransactionService
{
    public function getAll(): Collection
    {
        return Transaction::all();
    }

    public function getById(int $id): ?Transaction
    {
        return Transaction::find($id);
    }

    public function create(array $data): Transaction
    {
        return Transaction::create($data);
    }

    public function update(int $id, array $data): ?Transaction
    {
        $item = Transaction::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Transaction::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}