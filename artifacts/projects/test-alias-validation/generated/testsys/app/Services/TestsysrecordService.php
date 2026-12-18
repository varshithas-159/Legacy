<?php

namespace App\Services;

use App\Models\Testsysrecord;
use Illuminate\Database\Eloquent\Collection;

class TestsysrecordService
{
    public function getAll(): Collection
    {
        return Testsysrecord::all();
    }

    public function getById(int $id): ?Testsysrecord
    {
        return Testsysrecord::find($id);
    }

    public function create(array $data): Testsysrecord
    {
        return Testsysrecord::create($data);
    }

    public function update(int $id, array $data): ?Testsysrecord
    {
        $item = Testsysrecord::find($id);
        if (!$item) return null;
        $item->update($data);
        return $item;
    }

    public function delete(int $id): bool
    {
        $item = Testsysrecord::find($id);
        if (!$item) return false;
        return $item->delete();
    }
}