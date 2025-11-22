import React, { useEffect, useState } from 'react';
import { Tree } from 'react-arborist';
import { Folder, File, ChevronRight, ChevronDown } from 'lucide-react';
import clsx from 'clsx';

interface FileNode {
    id: string;
    name: string;
    children?: FileNode[];
    type: 'file' | 'directory';
}

interface FileTreeProps {
    onSelect: (path: string) => void;
}

export function FileTree({ onSelect }: FileTreeProps) {
    const [data, setData] = useState<FileNode[]>([]);

    useEffect(() => {
        fetch('http://localhost:8000/api/files/list?path=.')
            .then(res => res.json())
            .then(items => {
                // Transform flat list to tree if needed, or just use flat for MVP
                // The backend currently returns a flat list of the root dir.
                // react-arborist expects a tree structure.
                const nodes = items.map((item: any) => ({
                    id: item.path,
                    name: item.name,
                    children: item.type === 'directory' ? [] : undefined, // Empty children for now
                    type: item.type
                }));
                setData(nodes);
            });
    }, []);

    return (
        <div className="h-full w-full">
            <Tree
                initialData={data}
                openByDefault={false}
                width={256}
                indent={24}
                rowHeight={32}
                paddingTop={10}
                paddingBottom={10}
                padding={25} // Container padding
            >
                {({ node, style, state }) => (
                    <div
                        style={style}
                        className={clsx(
                            "flex items-center gap-2 cursor-pointer hover:bg-gray-800 px-2 text-sm select-none",
                            state.isSelected && "bg-gray-800 text-blue-400"
                        )}
                        onClick={() => {
                            node.toggle();
                            if (node.data.type === 'file') {
                                onSelect(node.id);
                            }
                        }}
                    >
                        <span className="text-gray-500">
                            {node.data.type === 'directory' ? (
                                node.isOpen ? <ChevronDown size={14} /> : <ChevronRight size={14} />
                            ) : <span className="w-3.5" />}
                        </span>

                        {node.data.type === 'directory' ? (
                            <Folder size={16} className="text-blue-400" />
                        ) : (
                            <File size={16} className="text-gray-400" />
                        )}

                        <span className="truncate">{node.data.name}</span>
                    </div>
                )}
            </Tree>
        </div>
    );
}
