import { useState } from "react";
import { Link, Tag } from "@/types";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Edit, Trash2, ExternalLink, Heart, Share2 } from "lucide-react";
import { Checkbox } from "@/components/ui/checkbox";
import TagBadge from "./TagBadge";
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle } from "@/components/ui/alert-dialog";
import { useAppLayout } from "@/hooks/useAppLayout";
import { hasSpecialTag, sortTagsByName } from "@/services/tagService";

interface LinksListProps {
  links: Link[];
  tags: Tag[];
  onLinkEdit: (link: Link) => void;
  onLinkDelete: (linkId: string) => void;
  onToggleFavorite: (linkId: string) => void;
  onToggleShare: (linkId: string) => void;
  selectedLinks: string[];
  onToggleSelection: (linkId: string) => void;
}

// Actions stay visible on touch screens (no hover) and appear on hover from `sm` up; liked or shared state is always shown.
const ACTION_VISIBILITY = "sm:opacity-0 sm:group-hover:opacity-100 sm:focus-visible:opacity-100";

const LinksList = ({ links, tags, onLinkEdit, onLinkDelete, onToggleFavorite, onToggleShare, selectedLinks, onToggleSelection }: LinksListProps) => {
  const [linkToDelete, setLinkToDelete] = useState<string | null>(null);
  const { handleTagSelect } = useAppLayout();

  const formatDate = (date: Date) => {
    return new Date(date).toLocaleDateString("en-US", {
      year: "numeric",
      month: "short",
      day: "numeric",
    });
  };

  const getTagsForLink = (link: Link) => {
    // Use tagObjects if available (from API), otherwise fall back to filtering tags list
    const linkTags = link.tagObjects && link.tagObjects.length > 0 ? link.tagObjects : tags.filter((tag) => link.tags.includes(tag.id));
    return sortTagsByName(linkTags);
  };

  const isFavorite = (link: Link) => {
    return hasSpecialTag(link, tags, "Favoris");
  };

  const isShared = (link: Link) => {
    return hasSpecialTag(link, tags, "Partage");
  };

  const confirmDelete = (id: string) => {
    setLinkToDelete(id);
  };

  const handleDelete = async () => {
    if (linkToDelete) {
      await onLinkDelete(linkToDelete);
      setLinkToDelete(null);
    }
  };

  const handleCancel = () => {
    setLinkToDelete(null);
  };

  return (
    <>
      {links.length > 0 ? (
        <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-4 sm:gap-5 lg:gap-6 p-3 sm:p-4 lg:p-6">
          {links.map((link) => (
            <Card
              key={link.id}
              className={`group overflow-hidden transition-all duration-200 hover:shadow-lg hover:-translate-y-0.5 border-muted/40 hover:border-primary/20 bg-card/80 backdrop-blur-sm flex flex-col ${
                selectedLinks.includes(link.id) ? "ring-2 ring-primary" : ""
              }`}
            >
              <CardHeader className="p-4 pb-3 flex-shrink-0">
                <div className="flex justify-between items-start gap-2">
                  <div className="flex items-start gap-2 flex-1 min-w-0">
                    <Checkbox checked={selectedLinks.includes(link.id)} onCheckedChange={() => onToggleSelection(link.id)} className="mt-1 flex-shrink-0" />
                    <CardTitle className="text-base sm:text-lg font-semibold line-clamp-2 flex-1 min-w-0">
                      <a href={link.url} target="_blank" rel="noopener noreferrer" className="text-primary hover:text-primary/80 group/link transition-colors">
                        <span className="group-hover/link:underline decoration-2">{link.title}</span>
                      </a>
                    </CardTitle>
                  </div>
                  <div className="flex space-x-1 flex-shrink-0">
                    <Button
                      variant="ghost"
                      size="icon"
                      className={`h-8 w-8 transition-opacity ${isFavorite(link) ? "" : ACTION_VISIBILITY} ${isFavorite(link) ? "text-red-500 hover:text-red-600" : "hover:text-red-500"} hover:bg-red-50 dark:hover:bg-red-950`}
                      onClick={() => onToggleFavorite(link.id)}
                      title={isFavorite(link) ? "Unlike" : "Like"}
                    >
                      <Heart size={14} fill={isFavorite(link) ? "currentColor" : "none"} />
                    </Button>
                    <Button
                      variant="ghost"
                      size="icon"
                      className={`h-8 w-8 transition-opacity ${isShared(link) ? "" : ACTION_VISIBILITY} ${isShared(link) ? "text-amber-700 hover:text-amber-800" : "hover:text-amber-700"} hover:bg-amber-50 dark:hover:bg-amber-950`}
                      onClick={() => onToggleShare(link.id)}
                      title={isShared(link) ? "Unshare" : "Share"}
                    >
                      <Share2 size={14} fill={isShared(link) ? "currentColor" : "none"} />
                    </Button>
                    <Button variant="ghost" size="icon" className={`h-8 w-8 transition-opacity hover:bg-primary/10 ${ACTION_VISIBILITY}`} onClick={() => onLinkEdit(link)} title="Edit">
                      <Edit size={14} />
                    </Button>
                    <Button variant="ghost" size="icon" className={`h-8 w-8 transition-opacity hover:text-destructive hover:bg-destructive/10 ${ACTION_VISIBILITY}`} onClick={() => confirmDelete(link.id)} title="Delete">
                      <Trash2 size={14} />
                    </Button>
                  </div>
                </div>
              </CardHeader>

              <div className="p-4 pt-0 pb-3 flex-grow">{link.description && <p className="text-sm text-muted-foreground line-clamp-3">{link.description}</p>}</div>

              <CardContent className="p-4 pt-0 flex-shrink-0">
                <div className="flex flex-wrap gap-1.5">
                  {getTagsForLink(link).map((tag) => (
                    <TagBadge key={tag.id} tag={tag} size="sm" onClick={() => handleTagSelect(tag.id)} />
                  ))}
                  {getTagsForLink(link).length === 0 && <span className="text-xs text-muted-foreground italic">No tags</span>}
                </div>
              </CardContent>

              <CardFooter className="p-4 pt-2 border-t border-muted/30 flex-shrink-0">
                <div className="flex items-center gap-1.5 text-xs text-muted-foreground">
                  <span className="font-medium">Added:</span>
                  <time>{formatDate(link.createdAt)}</time>
                </div>
              </CardFooter>
            </Card>
          ))}
        </div>
      ) : (
        <div className="text-center py-16 px-4">
          <div className="max-w-sm mx-auto space-y-3">
            <div className="text-5xl opacity-20">🔗</div>
            <h3 className="text-lg font-semibold text-foreground">No links found</h3>
            <p className="text-sm text-muted-foreground">Add your first link using the button above to get started!</p>
          </div>
        </div>
      )}

      <AlertDialog open={!!linkToDelete} onOpenChange={(open) => !open && setLinkToDelete(null)}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle>Delete Link</AlertDialogTitle>
            <AlertDialogDescription>Are you sure you want to delete this link? This action cannot be undone.</AlertDialogDescription>
          </AlertDialogHeader>
          <AlertDialogFooter>
            <AlertDialogCancel onClick={handleCancel}>Cancel</AlertDialogCancel>
            <AlertDialogAction onClick={handleDelete} className="bg-destructive text-destructive-foreground hover:bg-destructive/90">
              Delete
            </AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </>
  );
};

export default LinksList;
