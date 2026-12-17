from pygame import Color

from ..geometry.shapes import Rect
from .surface import SurfaceRect

__all__ = ["Group", "StaticGroup", "DynamicGroup", "SurfaceGroup", "RowsGroup", "StackGroup"]


class Group:
    def __init__(self, *shapes):
        self.shapes = list(shapes)

    def _update_group_dimensions(self): ...

    def _update_added_shapes(self, *shapes): ...

    def _update_shapes_x(self, dx):
        for shape in self.shapes:
            shape.move_x(dx)

    def _update_shapes_y(self, dy):
        for shape in self.shapes:
            shape.move_y(dy)

    def _update_shapes_pos(self, dx, dy):
        self._update_shapes_x(dx)
        self._update_shapes_y(dy)

    def draw(self, surface):
        for shape in self.shapes:
            shape.draw(surface)

    def tick(self, application):
        for shape in reversed(self.shapes):
            shape.tick(application)

    def set_shapes(self, shapes):
        self.shapes = shapes
        self._update_added_shapes(*shapes)
        self._update_group_dimensions()

    def append(self, shape):
        self.shapes.append(shape)
        self._update_added_shapes(shape)
        self._update_group_dimensions()

    def clear(self):
        self.shapes.clear()
        self._update_group_dimensions()

    def count(self, shape):
        return self.shapes.count(shape)

    def extend(self, shapes):
        self.shapes.extend(shapes)
        self._update_added_shapes(*shapes)
        self._update_group_dimensions()

    def index(self, shape, start=0, stop=0):
        return self.shapes.index(shape, start, stop)

    def insert(self, index, shape):
        self.shapes.insert(index, shape)
        self._update_added_shapes(shape)
        self._update_group_dimensions()

    def pop(self, index):
        self.shapes.pop(index)
        self._update_group_dimensions()

    def remove(self, shape):
        self.shapes.remove(shape)
        self._update_group_dimensions()

    def reverse(self):
        self.shapes.reverse()


class StaticGroup(Group, Rect):
    def __init__(self, x, y, shapes, width, height):
        Group.__init__(self, *shapes)
        Rect.__init__(self, x, y, width, height)
        self._update_group_dimensions()

    # TODO: unify this with RowsGroup
    #       Check where this function is used. Then make sure that, when new shapes are added, the function
    #       update_rows_alignment() is called again to update all the rows.
    def _update_added_shapes(self, *shapes):
        for shape in shapes:
            shape.move(self.x, self.y)

    # TODO: possibly update all shapes of self.rows?
    def _update_pos(self):
        pass

    def _update_width(self):
        Rect.set_width(self, max((shape.x2 - self.x for shape in self.shapes), default=0))

    def _update_height(self):
        Rect.set_height(self, max((shape.y2 - self.y for shape in self.shapes), default=0))

    def _update_size(self):
        self._update_width()
        self._update_height()

    # TODO: update to work with self.rows instead
    def _update_shape_alignment(self):
        pass

    def _update_group_dimensions(self):
        self._update_pos()
        self._update_size()
        self._update_shape_alignment()

    # TODO: change _update_shapes_x to work with self.rows
    def set_x(self, x):
        self._update_shapes_x(x - self.x)
        Rect.set_x(self, x)

    # TODO: change _update_shapes_y to work with self.rows
    def set_y(self, y):
        self._update_shapes_y(y - self.y)
        Rect.set_y(self, y)

    # TODO: change _update_shapes_pos to work with self.rows
    def set_pos(self, x, y):
        self._update_shapes_pos(x - self.x, y - self.y)
        Rect.set_x(self, x)
        Rect.set_y(self, y)

    # TODO: only _update_shape_alignment() should be changed (note already made)
    def set_width(self, width):
        Rect.set_width(self, width)
        self._update_shape_alignment()

    def set_height(self, height):
        Rect.set_height(self, height)
        self._update_shape_alignment()

    def set_size(self, width, height):
        Rect.set_size(self, width, height)
        self._update_shape_alignment()


class DynamicGroup(StaticGroup):
    def __init__(self, x, y, shapes, width, height):
        StaticGroup.__init__(self, 0, 0, shapes, width, height)
        self.move(x, y)

    def _update_added_shapes(self, *shapes):
        pass

    def _update_pos(self):
        Rect.set_x(self, min((shape.x for shape in self.shapes), default=self.x))
        Rect.set_y(self, min((shape.y for shape in self.shapes), default=self.y))


class SurfaceGroup(SurfaceRect, DynamicGroup):
    def __init__(self, x, y, shapes, width, height):
        SurfaceRect.__init__(self, x, y, width, height)
        DynamicGroup.__init__(self, x, y, shapes, width, height)
        self._update_draw()

    def _update_size(self):
        DynamicGroup._update_size(self)
        self._update_surface()

    def _update_draw(self):
        self.fill(Color(0, 0, 0, 0))
        for shape in self.shapes:
            shape.move(-self.x, -self.y)
            shape.draw(self)
            shape.move(self.x, self.y)

    def _update_group_dimensions(self):
        DynamicGroup._update_group_dimensions(self)
        self._update_draw()

    def set_x(self, x):
        self._update_shapes_x(x - self.x)
        SurfaceRect.set_x(self, x)

    def set_y(self, y):
        self._update_shapes_y(y - self.y)
        SurfaceRect.set_y(self, y)

    def set_width(self, width):
        SurfaceRect.set_width(self, width)
        self._update_size()
        self._update_shape_alignment()

    def set_height(self, height):
        SurfaceRect.set_height(self, height)
        self._update_size()
        self._update_shape_alignment()

    def set_size(self, width, height):
        SurfaceRect.set_size(self, width, height)
        self._update_size()
        self._update_shape_alignment()

    def tick(self, application):
        # TODO: Does this make sense? This doesn't catch all updates, and shapes e.g. buttons, interactables shouldn't
        #       be in a Group class altogether, they should be in a DynamicGroup.
        update = False
        for shape in self.shapes:
            if shape.tick(application) and not update:
                update = True
        if update:
            self._update_draw()
        return update


class RowsGroup(StaticGroup):
    def __init__(self, x, y, shapes, max_length, row_mode, shapes_mode, horizontal=True, dist_x=0,
                 dist_y=0):
        self.max_length = max_length
        self.row_mode = row_mode
        self.shapes_mode = shapes_mode
        self.horizontal = horizontal
        self.rows = list()

        self.dist_x = dist_x
        self.dist_y = dist_y

        StaticGroup.__init__(self, x, y, shapes, 0, 0)
        self.update_rows_alignment()

    def _update_shapes_x(self, dx):
        for row in self.rows:
            row.move_x(dx)

    def _update_shapes_y(self, dy):
        for row in self.rows:
            row.move_y(dy)

    def _update_shape_alignment(self): ...
        # """Position the rows within the RowsGroup using row_mode."""
        # for row in self.rows:
        #     layout = LayoutDefault.from_variable(self.row_mode, row)
        #     if self.horizontal:
        #         layout.align_from_rect_x(self)
        #     else:
        #         layout.align_from_rect_y(self)

    def _align_row_shapes(self, row): ...
        # """Position the shapes of a row within that row using shapes_mode."""
        # for shape in row.shapes:
            # layout = LayoutDefault.from_variable(self.shapes_mode, shape)
            # if self.horizontal:
                # layout.align_from_rect_y(row)
            # else:
                # layout.align_from_rect_x(row)

    def update_rows_alignment(self):
        self.rows.clear()
        max_length = max(self.max_length, self.width if self.horizontal else self.height)
        width = 0
        height = 0
        row = StaticGroup(self.x, self.y, [], 0, 0)

        for shape in self.shapes:
            if self.horizontal:
                if width + shape.width > max_length and len(row.shapes) > 0:
                    self._align_row_shapes(row)
                    self.rows.append(row)
                    width = 0
                    height += row.height
                    row = StaticGroup(self.x, self.y + height, [], 0, 0)
                shape.set_pos(width, 0)
                width += shape.width + self.dist_x
            else:
                if height + shape.height > max_length and len(row.shapes) > 0:
                    self._align_row_shapes(row)
                    self.rows.append(row)
                    height = 0
                    width += row.width
                    row = StaticGroup(self.x + width, self.y, [], 0, 0)
                shape.set_pos(0, height)
                height += shape.height + self.dist_y
            row.append(shape)
        self._align_row_shapes(row)
        self.rows.append(row)
        if self.horizontal:
            self.set_size(max_length, height + row.height)
        else:
            self.set_size(width + row.width, max_length)


class StackGroup(StaticGroup):
    # TODO: not done yet, StackGroup.append() and other functions do not yet work
    def __init__(self, x, y, shapes, horizontal=True, dist=0):
        self.horizontal = horizontal
        self.dist = dist
        StaticGroup.__init__(self, x, y, shapes, 0, 0)
        self.update_stack_alignment()

    # def _update_group_dimensions(self):
    #     pass

    def update_stack_alignment(self):
        if self.horizontal:
            x = self.x
            for shape in self.shapes:
                shape.set_pos(x, self.y)
                x += shape.width + self.dist
        else:
            y = self.y
            for shape in self.shapes:
                shape.set_pos(self.x, y)
                y += shape.height + self.dist
        self._update_pos()
        self._update_size()
