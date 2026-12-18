<?php

namespace App\Services;

use App\Models\Accountmaster;
use Illuminate\Database\Eloquent\Collection;

class AccountmasterService
{
    public function getAll(): Collection
    {
        return Accountmaster::all();
    }

    public function getById(int $id): ?Accountmaster
    {
        return Accountmaster::find($id);
    }

    public function create(array $data): Accountmaster
    {
        return Accountmaster::create($data);
    }

    public function update(int $id, array $data): ?Accountmaster
    {
        $item = Accountmaster::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Accountmaster::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}