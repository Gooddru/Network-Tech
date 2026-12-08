import os
import torch
import torch.distributed as dist
import torch.multiprocessing as mp

def worker(rank, world_size):
    os.environ["MASTER_ADDR"] = "localhost"
    os.environ["MASTER_PORT"] = "12355"
    dist.init_process_group("gloo", rank=rank, world_size=world_size)

    tensor = torch.tensor([float(rank + 1)] * 4)
    print(f"[Узел {rank}] До AllReduce: {tensor.tolist()}")

    dist.all_reduce(tensor, op=dist.ReduceOp.SUM)
    tensor /= world_size
    print(f"[Узел {rank}] После AllReduce (среднее): {tensor.tolist()}")

    dist.destroy_process_group()

if __name__ == "__main__":
    world_size = 4
    mp.spawn(worker, args=(world_size,), nprocs=world_size, join=True)
