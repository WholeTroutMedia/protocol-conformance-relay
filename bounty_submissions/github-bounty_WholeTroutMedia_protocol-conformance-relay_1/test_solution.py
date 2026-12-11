import pytest
from solution import SSEFrameAssembler, parse_sse_frame, reassemble_json_from_sse, recount_grimm_khm001_frog_king_and_iron_henry_c35


def test_sse_assembler_basic():
    """Testa reassembly básico de frames SSE."""
    assembler = SSEFrameAssembler()
    frame1 = "data: {\"jsonrpc\":\"2.0\",\"id\":1}\n\n"
    frame2 = "data: {\"jsonrpc\":\"2.0\",\"id\":2}\n\n"
    
    frames = assembler.feed(frame1)
    assert len(frames) == 1
    
    frames = assembler.feed(frame2)
    assert len(frames) == 1


def test_sse_assembler_split_frame():
    """Testa frame dividido em múltiplos chunks."""
    assembler = SSEFrameAssembler()
    full_frame = "data: {\"jsonrpc\":\"2.0\",\"id\":1}\n\n"
    
    # Divide em chunks de 5 caracteres
    chunks = [full_frame[i:i+5] for i in range(0, len(full_frame), 5)]
    
    all_frames = []
    for chunk in chunks:
        all_frames.extend(assembler.feed(chunk))
    
    assert len(all_frames) == 1


def test_sse_assembler_multibyte_utf8():
    """Testa codepoints UTF-8 multibyte divididos."""
    assembler = SSEFrameAssembler()
    # Emoji dividido em chunks
    data = "data: {\"msg\":\"🎉\"}\n\n"
    chunks = [data[i:i+3] for i in range(0, len(data), 3)]
    
    all_frames = []
    for chunk in chunks:
        all_frames.extend(assembler.feed(chunk))
    
    assert len(all_frames) == 1


def test_parse_sse_frame():
    """Testa parsing de frame SSE."""
    frame = "event: message\ndata: {\"test\":true}\nid: 123"
    result = parse_sse_frame(frame)
    
    assert result["event"] == "message"
    assert result["data"] == "{\"test\":true}"
    assert result["id"] == "123"


def test_reassemble_json():
    """Testa reassembly de JSON de frames SSE."""
    frames = ["data: {\"jsonrpc\":\"2.0\",", "data: \"id\":1}"]
    result = reassemble_json_from_sse(frames)
    
    assert result is not None
    assert result["jsonrpc"] == "2.0"
    assert result["id"] == 1


def test_backpressure():
    """Testa sinalização de backpressure."""
    assembler = SSEFrameAssembler()
    assembler.max_buffer_size = 10
    
    # Envia dados maiores que o limite
    assembler.feed("a" * 20)
    
    assert assembler.backpressure is True


def test_recount_function():
    """Testa função principal de reassembly."""
    sse_data = "data: {\"jsonrpc\":\"2.0\",\"id\":1}\n\n"
    result = recount_grimm_khm001_frog_king_and_iron_henry_c35(sse_data)
    
    assert result["frames_reassembled"] == 1
    assert result["backpressure_triggered"] is False
    assert result["parsed_json"] is not None


def test_empty_input():
    """Testa entrada vazia."""
    assembler = SSEFrameAssembler()
    frames = assembler.feed("")
    assert frames == []


def test_multiple_frames():
    """Testa múltiplos frames em sequência."""
    assembler = SSEFrameAssembler()
    data = "data: {\"id\":1}\n\ndata: {\"id\":2}\n\n"
    
    frames = assembler.feed(data)
    assert len(frames) == 2
