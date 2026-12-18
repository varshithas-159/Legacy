<?php

use Illuminate\Support\Facades\Route;

Route::get('/health', function () { return response()->json(['status' => 'healthy', 'service' => 'modernized-app']); });
Route::get('/info', function () { return response()->json(['framework' => 'Laravel 10', 'language' => 'PHP', 'version' => '8.2']); });
Route::apiResource('testsysrecords', \App\Http\Controllers\TestsysrecordController::class);
Route::post('/api/testsys_records/{code}', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'get_testsysrecord', 'data' => $request->all()]); });
Route::post('/api/testsys_records', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'list_testsys_records', 'data' => $request->all()]); });
Route::post('/api/testsys_records', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'create_testsysrecord', 'data' => $request->all()]); });