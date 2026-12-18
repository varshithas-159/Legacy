<?php

namespace App\Http\Controllers;

use App\Services\CustomerrecordService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

class CustomerrecordController extends Controller
{
    protected CustomerrecordService $service;

    public function __construct(CustomerrecordService $service)
    {
        $this->service = $service;
    }

    public function index(): JsonResponse
    {
        return response()->json(['status' => 'success', 'data' => $this->service->getAll()]);
    }

    public function show(int $id): JsonResponse
    {
        $item = $this->service->getById($id);
        if (!$item) return response()->json(['status' => 'error', 'message' => 'Not found'], 404);
        return response()->json(['status' => 'success', 'data' => $item]);
    }

    public function store(Request $request): JsonResponse
    {
        $created = $this->service->create($request->all());
        return response()->json(['status' => 'success', 'data' => $created], 201);
    }

    public function destroy(int $id): JsonResponse
    {
        $deleted = $this->service->delete($id);
        if (!$deleted) return response()->json(['status' => 'error', 'message' => 'Not found'], 404);
        return response()->json(['status' => 'success', 'message' => 'Deleted successfully']);
    }
}