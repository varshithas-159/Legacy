<?php

namespace App\Services;

use App\Models\Customer;
use Illuminate\Database\Eloquent\Collection;

class CustomerService
{
    public function getAll(): Collection
    {
        return Customer::all();
    }

    public function getById(int $id): ?Customer
    {
        return Customer::find($id);
    }

    public function create(array $data): Customer
    {
        return Customer::create($data);
    }

    public function update(int $id, array $data): ?Customer
    {
        $item = Customer::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Customer::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}