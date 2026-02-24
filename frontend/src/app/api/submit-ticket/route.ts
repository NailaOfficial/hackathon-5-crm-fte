import { NextRequest, NextResponse } from 'next/server';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
    const res = await fetch(`${backendUrl}/api/submit-ticket`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`Backend responded: ${res.status}`);
    const data = await res.json();
    return NextResponse.json(data);
  } catch (err) {
    // Generate a local ticket ID if backend is not available
    const ticketId = `TC-${Date.now().toString().slice(-6)}`;
    return NextResponse.json({ ticket_id: ticketId, status: 'queued', message: 'Ticket queued for processing' });
  }
}

export async function GET() {
  return NextResponse.json({ status: 'ok', service: 'TechCorp Support API Proxy' });
}
