<?php

namespace App\Services;

use App\Models\Account;
use Illuminate\Database\Eloquent\Collection;

class AccountService
{
    public function getAll(): Collection
    {
        return Account::all();
    }

    public function getById(int $id): ?Account
    {
        return Account::find($id);
    }

    public function create(array $data): Account
    {
        return Account::create($data);
    }

    public function update(int $id, array $data): ?Account
    {
        $item = Account::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Account::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}