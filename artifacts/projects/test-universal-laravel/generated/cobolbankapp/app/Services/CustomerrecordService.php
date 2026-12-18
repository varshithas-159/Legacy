<?php

namespace App\Services;

use App\Models\Customerrecord;
use Illuminate\Database\Eloquent\Collection;

class CustomerrecordService
{
    public function getAll(): Collection
    {
        return Customerrecord::all();
    }

    public function getById(int $id): ?Customerrecord
    {
        return Customerrecord::find($id);
    }

    public function create(array $data): Customerrecord
    {
        return Customerrecord::create($data);
    }

    public function update(int $id, array $data): ?Customerrecord
    {
        $item = Customerrecord::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Customerrecord::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}