<?php

namespace App\Services;

use App\Models\Transactionlog;
use Illuminate\Database\Eloquent\Collection;

class TransactionlogService
{
    public function getAll(): Collection
    {
        return Transactionlog::all();
    }

    public function getById(int $id): ?Transactionlog
    {
        return Transactionlog::find($id);
    }

    public function create(array $data): Transactionlog
    {
        return Transactionlog::create($data);
    }

    public function update(int $id, array $data): ?Transactionlog
    {
        $item = Transactionlog::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Transactionlog::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}