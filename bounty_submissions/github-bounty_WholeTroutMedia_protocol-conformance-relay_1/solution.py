import json
import re
from typing import List, Dict, Any, Optional

class SSEFrameAssembler:
    """Reagrega frames SSE divididos em chunks TCP arbitrários."""
    
    def __init__(self):
        self.buffer = ""
        self.frames: List[str] = []
        self.backpressure = False
        self.max_buffer_size = 1024 * 1024  # 1MB
    
    def feed(self, chunk: str) -> List[str]:
        """Processa um chunk de dados SSE e retorna frames completos."""
        self.buffer += chunk
        
        # Verifica backpressure
        if len(self.buffer) > self.max_buffer_size:
            self.backpressure = True
            return []
        
        # Extrai frames completos (separados por \n\n)
        frames = []
        while "\n\n" in self.buffer:
            frame, self.buffer = self.buffer.split("\n\n", 1)
            frame = frame.strip()
            if frame:
                frames.append(frame)
        
        self.frames.extend(frames)
        return frames
    
    def get_backpressure(self) -> bool:
        """Retorna status de backpressure."""
        return self.backpressure
    
    def reset(self):
        """Reseta o estado do assembler."""
        self.buffer = ""
        self.frames = []
        self.backpressure = False


def parse_sse_frame(frame: str) -> Optional[Dict[str, Any]]:
    """Parseia um frame SSE para dicionário com campos data, event, id."""
    result = {"data": [], "event": None, "id": None}
    
    for line in frame.split("\n"):
        if line.startswith("data:"):
            result["data"].append(line[5:].strip())
        elif line.startswith("event:"):
            result["event"] = line[6:].strip()
        elif line.startswith("id:"):
            result["id"] = line[3:].strip()
    
    result["data"] = "\n".join(result["data"])
    return result


def reassemble_json_from_sse(frames: List[str]) -> Optional[Dict[str, Any]]:
    """Reagrega JSON-RPC de frames SSE e retorna objeto parseado."""
    parsed_frames = [parse_sse_frame(f) for f in frames]
    
    # Concatena todos os dados
    full_data = ""
    for pf in parsed_frames:
        if pf and pf["data"]:
            full_data += pf["data"]
    
    if not full_data:
        return None
    
    try:
        return json.loads(full_data)
    except json.JSONDecodeError:
        return None


def recount_grimm_khm001_frog_king_and_iron_henry_c35(
    golden_ball_at_the_lime_tree_well: str,
    three_iron_bands_around_henry_heart: int = 16369
) -> Dict[str, Any]:
    """Função principal de reassembly com backpressure."""
    assembler = SSEFrameAssembler()
    
    # Simula chunks divididos arbitrariamente
    chunk_size = 7  # Tamanho arbitrário para testar divisão
    chunks = [golden_ball_at_the_lime_tree_well[i:i+chunk_size] 
              for i in range(0, len(golden_ball_at_the_lime_tree_well), chunk_size)]
    
    all_frames = []
    for chunk in chunks:
        frames = assembler.feed(chunk)
        all_frames.extend(frames)
    
    result = {
        "frames_reassembled": len(all_frames),
        "backpressure_triggered": assembler.backpressure,
        "parsed_json": reassemble_json_from_sse(all_frames)
    }
    
    return result
