export default function TodoItem({tarea, toggleComplete}) {

    return (
        <div className="flex items-center gap-3 mb-2  p-2 border-b">
            <span>{tarea.texto}</span>
            <input type="checkbox" checked={tarea.completada} onChange={() => toggleComplete(tarea.id)} />
            
        </div>
    );
}
